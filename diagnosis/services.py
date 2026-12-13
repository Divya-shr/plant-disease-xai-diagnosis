import json
import logging
from pathlib import Path

import joblib
import numpy as np
from django.conf import settings
from PIL import Image

logger = logging.getLogger(__name__)
_MODEL_CACHE = None


def model_artifacts_status():
    root = Path(settings.MODEL_DIR)
    required = [
        root / "efficientnetv2b1_backbone.keras",
        root / "random_forest.joblib",
        root / "labels.json",
    ]
    missing = [p.name for p in required if not p.is_file()]
    return {"ready": not missing, "missing": missing}


def _load_bundle():
    global _MODEL_CACHE

    if _MODEL_CACHE is not None:
        return _MODEL_CACHE

    if not model_artifacts_status()["ready"]:
        return None

    try:
        import tensorflow as tf

        root = Path(settings.MODEL_DIR)
        backbone = tf.keras.models.load_model(
            root / "efficientnetv2b1_backbone.keras",
            compile=False,
        )
        classifier = joblib.load(root / "random_forest.joblib")
        labels = json.loads(
            (root / "labels.json").read_text(encoding="utf-8")
        )

        if not isinstance(labels, list) or not labels:
            raise ValueError("labels.json must contain a non-empty JSON array.")

        if not all(isinstance(label, str) and label.strip() for label in labels):
            raise ValueError("Every class label must be a non-empty string.")

        if len(set(labels)) != len(labels):
            raise ValueError("Duplicate class labels detected.")

        if not hasattr(classifier, "classes_"):
            raise ValueError("Random Forest is not fitted.")

        if list(classifier.classes_) != list(range(len(labels))):
            raise ValueError("Classifier classes do not match labels.json.")

        if not hasattr(classifier, "n_features_in_"):
            raise ValueError("Classifier feature count is unavailable.")

        input_shape = backbone.input_shape
        output_shape = backbone.output_shape

        if isinstance(input_shape, list) or isinstance(output_shape, list):
            raise ValueError("Multiple-input/output models are unsupported.")

        if len(input_shape) != 4 or tuple(input_shape[1:]) != (240, 240, 3):
            raise ValueError(f"Unexpected backbone input shape: {input_shape}")

        if len(output_shape) != 4 or output_shape[-1] != classifier.n_features_in_:
            raise ValueError(
                f"Backbone output {output_shape} is incompatible with "
                f"{classifier.n_features_in_} classifier features."
            )

        _MODEL_CACHE = (backbone, classifier, labels)
        logger.info("Verdant.AI model bundle loaded and validated.")
        return _MODEL_CACHE

    except Exception:
        logger.exception("Verdant.AI model bundle validation failed.")
        return None


def _jet_colormap(values):
    """Convert a normalized 2D array into an RGB heatmap without Matplotlib."""
    x = np.clip(values, 0.0, 1.0)
    red = np.clip(1.5 - np.abs(4.0 * x - 3.0), 0.0, 1.0)
    green = np.clip(1.5 - np.abs(4.0 * x - 2.0), 0.0, 1.0)
    blue = np.clip(1.5 - np.abs(4.0 * x - 1.0), 0.0, 1.0)

    rgb = np.stack([red, green, blue], axis=-1)
    return np.uint8(rgb * 255)


def predict_and_explain(image_path, explanation_path):
    """
    Predict using the verified CNN + Random Forest bundle.
    The overlay is approximate and is not a disease segmentation mask.
    """
    bundle = _load_bundle()

    if bundle is None:
        return {
            "status": "not_configured",
            "message": (
                "The model bundle could not be loaded or verified. "
                "Check the server log before enabling predictions."
            ),
            "predicted_class": "",
            "confidence": None,
            "explanation_created": False,
        }

    backbone, classifier, labels = bundle

    try:
        # Keep the original image at its uploaded resolution for display.
        with Image.open(image_path) as source:
            original_image = source.convert("RGB")

        # This must match the preprocessing used when training the RF.
        model_image = original_image.resize(
            (240, 240),
            resample=Image.Resampling.BILINEAR,
        )
        batch = np.expand_dims(
            np.asarray(model_image, dtype=np.float32),
            axis=0,
        )

        activation = np.asarray(backbone.predict(batch, verbose=0))

        if activation.ndim != 4 or not np.isfinite(activation).all():
            raise ValueError("Backbone returned invalid feature maps.")

        feature_vector = activation.mean(axis=(1, 2))

        if feature_vector.shape[1] != classifier.n_features_in_:
            raise ValueError("Extracted feature dimensions do not match.")

        predicted_index = int(classifier.predict(feature_vector)[0])

        if not 0 <= predicted_index < len(labels):
            raise ValueError("Prediction index is outside labels.json.")

        predicted_name = labels[predicted_index]

        confidence = None
        if hasattr(classifier, "predict_proba"):
            probabilities = classifier.predict_proba(feature_vector)[0]
            class_positions = list(classifier.classes_)
            if predicted_index in class_positions:
                confidence = float(
                    probabilities[class_positions.index(predicted_index)]
                )

        # Explanation is optional; prediction can succeed if a heatmap
        # cannot be generated. Never replace the original leaf with a heatmap.
        explanation_created = False
        importances = getattr(classifier, "feature_importances_", None)

        if (
            importances is not None
            and len(importances) == activation.shape[-1]
        ):
            heat = np.tensordot(
                activation[0],
                np.asarray(importances, dtype=np.float32),
                axes=([-1], [0]),
            )
            heat = np.maximum(heat, 0)

            if np.isfinite(heat).all() and float(heat.max()) > float(heat.min()):
                heat = (heat - heat.min()) / (heat.max() - heat.min())

                # Upscale the heatmap only. Never resize or blur the leaf overlay.
                heat_image = Image.fromarray(
                    np.uint8(heat * 255)
                ).resize(
                    original_image.size,
                    resample=Image.Resampling.BICUBIC,
                )

                heat_values = np.asarray(
                    heat_image, dtype=np.float32
                ) / 255.0

                colored_heat = Image.fromarray(
                    _jet_colormap(heat_values), mode="RGB"
                )

                # Low opacity keeps the original image details visible.
                overlay = Image.blend(
                    original_image,
                    colored_heat,
                    alpha=0.25,
                )

                output_path = Path(explanation_path)
                output_path.parent.mkdir(parents=True, exist_ok=True)
                overlay.save(output_path, format="PNG")
                explanation_created = True

        return {
            "status": "success",
            "message": "Prediction completed using the verified model bundle.",
            "predicted_class": predicted_name,
            "confidence": confidence,
            "explanation_created": explanation_created,
        }

    except Exception:
        logger.exception("Verdant.AI inference failed.")
        return {
            "status": "error",
            "message": (
                "Prediction failed. Check the Django server log for the "
                "underlying error. No diagnosis should be shown for this image."
            ),
            "predicted_class": "",
            "confidence": None,
            "explanation_created": False,
        }




def advisory_for(disease_name):
    """
    Return disease-specific fertilizer, pesticide and irrigation guidance.
    Recommendations are preliminary and must be verified locally.
    """
    import re

    def normalize(value):
        # Handle labels such as Tomato_Late_blight,
        # Tomato___Late_blight and Tomato Late blight.
        return re.sub(r"[^a-z0-9]+", "_", (value or "").lower()).strip("_")

    recommendations = {
        "pepper_bell_healthy": {
            "title": "Healthy Bell Pepper",
            "summary": "No disease was identified by the model. Continue preventive crop care.",
            "fertilizer": "Use soil-test-based NPK fertilizer appropriate for bell pepper and its growth stage. Avoid excessive nitrogen.",
            "pesticide": "No disease pesticide is indicated for a healthy classification. Monitor for pests and new symptoms.",
            "irrigation": "Prefer drip irrigation and maintain consistent soil moisture. Avoid waterlogging and prolonged leaf wetness.",
            "actions": [
                "Inspect leaves and fruit regularly.",
                "Maintain spacing and field hygiene.",
                "Confirm nutrient needs through soil testing.",
            ],
        },
        "potato_early_blight": {
            "title": "Potato Early Blight",
            "summary": "Early blight can cause brown leaf spots with concentric rings, often on older leaves.",
            "fertilizer": "Maintain balanced NPK nutrition based on soil tests. Correct deficiencies; fertilizer does not cure the infection.",
            "pesticide": "For a confirmed infection, consult local agricultural guidance for registered potato early-blight fungicides. Follow the label and rotate approved modes of action.",
            "irrigation": "Use drip or furrow irrigation where suitable. Avoid prolonged leaf wetness and overhead watering late in the day.",
            "actions": [
                "Inspect older and lower leaves for expanding lesions.",
                "Remove affected plant debris where appropriate.",
                "Rotate crops and improve airflow.",
            ],
        },
        "potato_late_blight": {
            "title": "Potato Late Blight",
            "summary": "Late blight can spread rapidly in cool, wet conditions. Prompt expert confirmation is important.",
            "fertilizer": "Use balanced, soil-test-based nutrition. Fertilizer cannot cure late blight.",
            "pesticide": "Seek prompt local agricultural advice about fungicides registered for potato late blight. Use only locally approved products and follow their labels.",
            "irrigation": "Avoid overhead irrigation where possible. Prevent standing water and maintain effective drainage.",
            "actions": [
                "Inspect nearby potato plants for similar symptoms.",
                "Avoid moving potentially infected plant material through the field.",
                "Seek prompt expert advice if symptoms spread rapidly.",
            ],
        },
        "potato_healthy": {
            "title": "Healthy Potato",
            "summary": "The model classified the leaf as healthy; continue regular crop monitoring.",
            "fertilizer": "Choose fertilizer according to soil test results, crop stage and local potato recommendations.",
            "pesticide": "No disease pesticide is indicated by this classification. Continue pest and disease scouting.",
            "irrigation": "Maintain consistent soil moisture while avoiding waterlogging. Adjust irrigation to soil and weather conditions.",
            "actions": [
                "Use healthy seed tubers.",
                "Maintain field drainage.",
                "Monitor foliage for new symptoms.",
            ],
        },
        "tomato_bacterial_spot": {
            "title": "Tomato Bacterial Spot",
            "summary": "Bacterial spot can cause dark lesions on leaves and fruit. Similar symptoms can have other causes.",
            "fertilizer": "Use balanced nutrition based on soil testing. Fertilizer does not eliminate bacterial infection.",
            "pesticide": "Ask a local agricultural specialist about registered bacterial-spot treatments. Copper products may have limited effectiveness and are not suitable in every location.",
            "irrigation": "Prefer drip irrigation. Avoid splashing water between plants and handling wet foliage.",
            "actions": [
                "Clean tools between affected areas.",
                "Use healthy transplants and follow local sanitation guidance.",
                "Confirm the disease before choosing treatment.",
            ],
        },
        "tomato_early_blight": {
            "title": "Tomato Early Blight",
            "summary": "Early blight often causes brown spots with concentric rings, particularly on older leaves.",
            "fertilizer": "Maintain balanced NPK nutrition according to soil tests. Avoid excess nitrogen.",
            "pesticide": "For a confirmed infection, consult local guidance about registered tomato early-blight fungicides. Follow the product label and resistance-management advice.",
            "irrigation": "Use drip irrigation where possible. Water near the soil and avoid prolonged leaf wetness.",
            "actions": [
                "Inspect and manage affected lower leaves appropriately.",
                "Improve airflow and control weeds.",
                "Rotate crops where practical.",
            ],
        },
        "tomato_late_blight": {
            "title": "Tomato Late Blight",
            "summary": "Late blight may cause rapidly expanding dark or water-soaked lesions. Rapid spread warrants prompt confirmation.",
            "fertilizer": "Use balanced fertilizer based on soil tests. Fertilizer does not cure late blight.",
            "pesticide": "Consult a local agricultural specialist promptly about products registered for tomato late blight. Follow label directions and resistance-management guidance.",
            "irrigation": "Avoid overhead watering where possible. Water at the root zone and maintain good drainage.",
            "actions": [
                "Inspect neighboring plants for similar symptoms.",
                "Follow local guidance for managing affected plant material.",
                "Seek expert confirmation if symptoms spread quickly.",
            ],
        },
        "tomato_leaf_mold": {
            "title": "Tomato Leaf Mold",
            "summary": "Leaf mold is favored by high humidity and may produce pale upper-leaf patches with olive-colored growth underneath.",
            "fertilizer": "Use balanced fertilizer based on soil tests. Avoid excessive nitrogen and dense foliage.",
            "pesticide": "If confirmed, ask a local specialist about registered leaf-mold fungicides. Follow the product label.",
            "irrigation": "Use drip irrigation and avoid wetting leaves. Improve ventilation and airflow.",
            "actions": [
                "Inspect the undersides of leaves.",
                "Improve plant spacing and ventilation.",
                "Remove affected material where appropriate.",
            ],
        },
        "tomato_septoria_leaf_spot": {
            "title": "Tomato Septoria Leaf Spot",
            "summary": "Septoria often causes numerous small circular spots with pale centers and dark margins.",
            "fertilizer": "Maintain balanced nutrition using soil-test results. Fertilizer does not cure leaf spot.",
            "pesticide": "For confirmed disease, consult local guidance about registered tomato leaf-spot fungicides and follow label instructions.",
            "irrigation": "Water at the base of plants. Avoid splashing soil onto leaves and prolonged leaf wetness.",
            "actions": [
                "Manage affected lower leaves appropriately.",
                "Remove diseased plant debris where appropriate.",
                "Rotate crops and avoid working among wet plants.",
            ],
        },
        "tomato_target_spot": {
            "title": "Tomato Target Spot",
            "summary": "Target spot can cause brown lesions with concentric rings and may resemble other tomato diseases.",
            "fertilizer": "Use balanced nutrition according to soil tests and crop needs.",
            "pesticide": "Confirm the disease before selecting a registered fungicide. Consult local guidance and follow the product label.",
            "irrigation": "Prefer drip irrigation, reduce leaf wetness and improve airflow.",
            "actions": [
                "Inspect both sides of affected leaves.",
                "Monitor nearby plants.",
                "Remove severely affected material where appropriate.",
            ],
        },
        "tomato_healthy": {
            "title": "Healthy Tomato",
            "summary": "The model classified the leaf as healthy. This does not guarantee the whole plant is disease-free.",
            "fertilizer": "Use fertilizer based on soil-test results and the tomato growth stage.",
            "pesticide": "No disease pesticide is indicated by a healthy classification. Continue monitoring for pests and symptoms.",
            "irrigation": "Water consistently at the root zone. Avoid waterlogging and unnecessary leaf wetness.",
            "actions": [
                "Inspect new growth, leaf undersides and fruit.",
                "Maintain good airflow and sanitation.",
                "Monitor regularly for new symptoms.",
            ],
        },
    }

    key = normalize(disease_name)

    # Match the complete normalized label first.
    result = recommendations.get(key)

    # Allow common PlantVillage label prefixes and aliases.
    if result is None:
        aliases = {
            "pepper_bell_healthy": ["bell_pepper_healthy", "pepper_healthy"],
            "tomato_bacterial_spot": ["tomato_bacterial_spot"],
            "tomato_early_blight": ["tomato_early_blight"],
            "tomato_late_blight": ["tomato_late_blight"],
            "tomato_leaf_mold": ["tomato_leaf_mold"],
            "tomato_septoria_leaf_spot": ["tomato_septoria_leaf_spot"],
            "tomato_target_spot": ["tomato_target_spot"],
            "tomato_healthy": ["tomato_healthy"],
            "potato_early_blight": ["potato_early_blight"],
            "potato_late_blight": ["potato_late_blight"],
            "potato_healthy": ["potato_healthy"],
        }
        for target, variants in aliases.items():
            if key in variants:
                result = recommendations.get(target)
                if result:
                    break

    if result:
        return result

    return {
        "title": f"Guidance for {disease_name or 'unrecognized class'}",
        "summary": "No verified disease-specific recommendation is configured for this exact model label.",
        "fertilizer": "Do not select fertilizer from the prediction alone. Use soil testing and crop-specific local recommendations.",
        "pesticide": "Do not apply a pesticide based only on this prediction. Confirm the disease and use only locally registered products according to their labels.",
        "irrigation": "Maintain suitable soil moisture, avoid waterlogging and adapt irrigation to the crop, soil and weather.",
        "actions": [
            "Check the exact label in models/labels.json.",
            "Compare symptoms with a trusted agricultural diagnostic resource.",
            "Consult a local agricultural extension officer before treatment.",
        ],
    }


    result = recommendations.get(name)

    if result:
        return result

    return {
        "title": "Disease not in recommendation database",
        "summary": (
            "The predicted label does not match a configured recommendation. "
            "Confirm the class name and have the disease identified by a specialist."
        ),
        "fertilizer": "Do not prescribe fertilizer without understanding crop needs and soil conditions.",
        "pesticide": "Do not select a pesticide from an unverified prediction. Obtain expert confirmation and use only locally registered products.",
        "irrigation": "Maintain appropriate soil moisture and avoid waterlogging. Adapt watering to the crop, soil and weather.",
        "actions": [
            "Check the predicted class against models/labels.json.",
            "Compare symptoms with a trusted agricultural diagnostic resource.",
            "Consult a local agricultural extension officer before treatment."
        ],
    }
