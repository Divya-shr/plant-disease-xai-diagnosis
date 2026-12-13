from pathlib import Path
from uuid import uuid4

from django.conf import settings
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .recommendations import get_recommendation
from .products import (
    FERTILIZER_PRODUCTS_BY_CROP,
    PESTICIDE_PRODUCTS_BY_CROP,
    IRRIGATION_PRODUCTS_BY_CROP,
)

from .forms import LeafUploadForm
from .models import Diagnosis
from .services import advisory_for, model_artifacts_status, predict_and_explain

def dashboard(request):
    recent_records = Diagnosis.objects.all()
    total = Diagnosis.objects.count()
    successful = Diagnosis.objects.filter(model_status="success").count()

    return render(request, "diagnosis/dashboard.html", {
        "recent_records": recent_records,
        "total_analyses": total,
        "successful_analyses": successful,
        "model_status": model_artifacts_status(),
    })

def detect(request):
    if request.method == "POST":
        form = LeafUploadForm(request.POST, request.FILES)
        if form.is_valid():
            record = form.save()
            explanation_path = Path(settings.MEDIA_ROOT) / "explanations" / f"{uuid4().hex}.png"
            explanation_path.parent.mkdir(parents=True, exist_ok=True)
            result = predict_and_explain(record.image.path, str(explanation_path))
            record.model_status = result["status"]
            record.predicted_class = result.get("predicted_class", "")
            record.confidence = result.get("confidence")
            if result.get("explanation_created"):
                # Save relative to MEDIA_ROOT.
                relative = explanation_path.relative_to(settings.MEDIA_ROOT)
                record.explanation_image.name = explanation_path.relative_to(
                    settings.MEDIA_ROOT
                ).as_posix()
            elif explanation_path.exists():
                explanation_path.unlink()
            if result["status"] == "success":
                record.advisory_text = advisory_for(record.predicted_class)["summary"]
            record.save()
            request.session["latest_diagnosis_id"] = record.pk
            if result["status"] != "success":
                messages.warning(request, result["message"])
            return redirect("results", pk=record.pk)
    else:
        form = LeafUploadForm()
    return render(request, "diagnosis/detect.html", {
        "form": form,
        "model_status": model_artifacts_status(),
    })



def results(request, pk):
    record = get_object_or_404(Diagnosis, pk=pk)

    advisory = (
        advisory_for(record.predicted_class)
        if record.predicted_class
        else None
    )

    recommendations = (
        get_recommendation(record.predicted_class)
        if record.predicted_class
        else None
    )

    print("PREDICTED CLASS:", repr(record.predicted_class))
    print("RECOMMENDATIONS FOUND:", recommendations is not None)

    return render(request, "diagnosis/results.html", {
        "record": record,
        "advisory": advisory,
        "recommendations": recommendations,
        "model_status": model_artifacts_status(),
    })



def advisory(request, pk=None):
    record = get_object_or_404(Diagnosis, pk=pk) if pk else None

    disease = (
        (record.predicted_class or "").strip()
        if record else ""
    )
    disease_lower = disease.lower().replace("_", " ").replace("-", " ")

    topic = request.GET.get("topic", "fertilizer").strip().lower()
    allowed_topics = {"fertilizer", "pesticide", "irrigation"}

    if topic not in allowed_topics:
        topic = "fertilizer"

    # Identify the broad diagnosis type from the model's class label.
    if not disease:
        category = "unknown"
        category_label = "No diagnosis available"
    elif any(word in disease_lower for word in ("healthy", "normal")):
        category = "healthy"
        category_label = "Healthy"
    elif any(word in disease_lower for word in (
        "virus", "viral", "mosaic", "yellow curl", "leaf curl"
    )):
        category = "viral"
        category_label = "Possible viral disease"
    elif any(word in disease_lower for word in (
        "bacterial", "bacteria", "bacterial spot", "bacterial blight"
    )):
        category = "bacterial"
        category_label = "Possible bacterial disease"
    elif any(word in disease_lower for word in (
        "mite", "aphid", "whitefly", "thrip", "thrips", "insect",
        "pest", "leaf miner", "leafminer", "mealybug", "caterpillar"
    )):
        category = "pest"
        category_label = "Possible pest damage"
    elif any(word in disease_lower for word in (
        "blight", "mildew", "rust", "mold", "mould", "fungal",
        "fungus", "rot", "anthracnose", "septoria", "leaf spot",
        "leafspot", "scab", "powdery", "downy"
    )):
        category = "fungal"
        category_label = "Possible fungal disease"
    else:
        category = "unknown"
        category_label = "Diagnosis needs confirmation"

    plant_name = disease.replace("_", " ").replace("-", " ") if disease else "your plant"
    if plant_name:
        plant_name = plant_name.title()

    # Each topic has different content for the predicted category.
    guidance = {
        "fertilizer": {
            "healthy": {
                "recommendation": (
                    "Maintain balanced nutrition rather than applying extra fertilizer "
                    "without evidence of a deficiency."
                ),
                "points": [
                    "Choose a fertilizer appropriate for the crop and its growth stage.",
                    "Use soil-test results, where available, to decide which nutrients are needed.",
                    "Apply the recommended dose evenly and avoid placing concentrated fertilizer against stems or roots.",
                    "Keep a record of fertilizer applications and monitor new growth for changes.",
                ],
            },
            "fungal": {
                "recommendation": (
                    "Support recovery with balanced nutrition. Fertilizer will not cure a fungal "
                    "disease, and excessive nitrogen can encourage soft, dense growth in some crops."
                ),
                "points": [
                    "Avoid applying extra nitrogen unless a nutrient deficiency is supported by evidence.",
                    "Use soil-test results or locally recommended crop nutrient rates to guide applications.",
                    "Remove or manage diseased plant material according to crop-specific recommendations.",
                    "Track new growth after improving disease management; do not expect fertilizer to remove existing lesions.",
                ],
            },
            "bacterial": {
                "recommendation": (
                    "Maintain balanced plant nutrition while addressing the suspected bacterial problem. "
                    "Fertilizer alone cannot control a bacterial disease."
                ),
                "points": [
                    "Avoid excessive fertilizer, particularly when the plant is stressed.",
                    "Base nutrient applications on the crop's needs and soil-test results when available.",
                    "Avoid handling wet plants and clean tools between affected plants.",
                    "Monitor new leaves and seek local crop advice if symptoms continue to spread.",
                ],
            },
            "viral": {
                "recommendation": (
                    "Keep nutrition balanced, but do not expect fertilizer to cure a viral infection. "
                    "Check whether symptoms could instead be caused by nutrient deficiency or another stress."
                ),
                "points": [
                    "Use crop-appropriate nutrient rates rather than increasing fertilizer to treat leaf discoloration.",
                    "Compare symptoms on new growth and unaffected plants.",
                    "Check for insect vectors, such as aphids or whiteflies, if they are relevant to the crop.",
                    "Ask a local agricultural expert to confirm the diagnosis before making major nutrient changes.",
                ],
            },
            "pest": {
                "recommendation": (
                    "Maintain healthy growth with balanced nutrition while identifying the pest. "
                    "Fertilizer does not remove insects or mites."
                ),
                "points": [
                    "Inspect the undersides of leaves and growing tips for pests and feeding damage.",
                    "Use soil-test results and crop recommendations to determine nutrient needs.",
                    "Avoid excessive nitrogen that may produce tender growth attractive to some pests.",
                    "Monitor new growth after implementing an appropriate pest-management plan.",
                ],
            },
            "unknown": {
                "recommendation": (
                    "Because the diagnosis is not clearly identified, avoid changing fertilizer rates "
                    "until nutrient needs and the cause of the symptoms have been checked."
                ),
                "points": [
                    "Check the crop's usual nutrient requirements and recent fertilizer history.",
                    "Look for patterns such as yellowing of older versus newer leaves.",
                    "Use soil testing where practical before applying corrective nutrients.",
                    "Confirm whether symptoms are due to disease, pests, watering, or nutrient deficiency.",
                ],
            },
        },
        "pesticide": {
            "healthy": {
                "recommendation": (
                    "No pesticide treatment is indicated by a healthy classification alone. "
                    "Monitor the plant and treat only when a pest or disease is identified."
                ),
                "points": [
                    "Inspect leaves regularly for new spots, insects, webbing, or unusual growth.",
                    "Use prevention measures suited to the crop, including clean tools and healthy planting material.",
                    "Identify a specific pest or disease before selecting a treatment.",
                    "If a problem appears, obtain a reliable diagnosis before applying a pesticide.",
                ],
            },
            "fungal": {
                "recommendation": (
                    "The predicted category may indicate a fungal disease, but the exact cause should be "
                    "confirmed. A fungicide may help some fungal diseases when an appropriate product is "
                    "registered for the crop and disease."
                ),
                "points": [
                    "Remove or manage infected plant debris as recommended for the crop.",
                    "Improve air circulation and avoid prolonged leaf wetness where practical.",
                    "Confirm the disease before choosing a fungicide; different fungi require different management.",
                    "Use only locally registered products whose labels specifically cover the crop and target disease, following all label directions.",
                ],
            },
            "bacterial": {
                "recommendation": (
                    "The predicted category may indicate bacterial disease. Many bacterial diseases are "
                    "managed primarily through prevention, sanitation, and reducing spread; pesticides "
                    "may not cure an established infection."
                ),
                "points": [
                    "Avoid working among plants when foliage is wet, where practical.",
                    "Clean tools and avoid moving contaminated plant material between plants.",
                    "Remove severely affected material where recommended for the crop.",
                    "Seek local agricultural advice before using any bactericide or copper-based product; use only if registered and label-approved for the crop and problem.",
                ],
            },
            "viral": {
                "recommendation": (
                    "There is no pesticide that cures a plant once it has a viral infection. "
                    "Management focuses on preventing spread and, where relevant, controlling the insect vectors."
                ),
                "points": [
                    "Confirm the diagnosis, since nutrient problems and other diseases can resemble viral symptoms.",
                    "Inspect for likely insect vectors such as aphids or whiteflies when relevant.",
                    "Use appropriate vector-management and weed-control practices recommended for the crop.",
                    "Follow local guidance on removing infected plants when necessary; choose any vector treatment only after identifying the pest.",
                ],
            },
            "pest": {
                "recommendation": (
                    "Identify the insect or mite before choosing a treatment. Integrated pest management "
                    "can reduce unnecessary pesticide use and help protect beneficial insects."
                ),
                "points": [
                    "Inspect the plant carefully and, if possible, identify the pest and its life stage.",
                    "Use physical removal or other non-chemical controls when suitable for the crop and pest.",
                    "Protect pollinators and beneficial insects when planning control measures.",
                    "If treatment is needed, use a locally registered product labelled for the identified pest and crop, exactly as directed.",
                ],
            },
            "unknown": {
                "recommendation": (
                    "Do not select a pesticide from an uncertain diagnosis. Disease symptoms and pest damage "
                    "can look similar, and the wrong treatment may harm the plant without solving the problem."
                ),
                "points": [
                    "Inspect both sides of leaves, stems, and nearby plants for signs of pests or disease.",
                    "Take clear photos of affected and healthy leaves for comparison.",
                    "Confirm the likely cause with a local agricultural extension service or qualified crop adviser.",
                    "Choose a treatment only after the problem has been identified and product suitability has been checked.",
                ],
            },
        },
        "irrigation": {
            "healthy": {
                "recommendation": (
                    "Keep soil moisture consistent with the crop's needs. Avoid both prolonged waterlogging "
                    "and severe drying."
                ),
                "points": [
                    "Check soil moisture near the root zone before watering.",
                    "Water deeply enough to reach the active roots, adjusting for soil type and weather.",
                    "Use well-drained soil and avoid leaving containers or beds waterlogged.",
                    "Adjust watering frequency during hot weather, rainfall, and different growth stages.",
                ],
            },
            "fungal": {
                "recommendation": (
                    "For many fungal leaf diseases, reducing prolonged leaf wetness can help limit spread. "
                    "The correct approach depends on the crop and the specific disease."
                ),
                "points": [
                    "Where practical, water at the soil level rather than wetting foliage.",
                    "Water early enough for accidental leaf wetness to dry during the day.",
                    "Avoid excessive irrigation and improve drainage if soil remains saturated.",
                    "Space plants and prune only as appropriate for the crop to improve air movement.",
                ],
            },
            "bacterial": {
                "recommendation": (
                    "Some bacterial diseases spread through splashing water or handling wet plants. "
                    "Manage irrigation to reduce splash and unnecessary leaf wetness."
                ),
                "points": [
                    "Use soil-level irrigation where practical and avoid unnecessary overhead watering.",
                    "Reduce water splash between plants, especially when symptoms are present.",
                    "Avoid handling or pruning plants while they are wet when practical.",
                    "Prevent waterlogging and adjust irrigation to the crop's root-zone needs.",
                ],
            },
            "viral": {
                "recommendation": (
                    "Irrigation does not cure a viral infection. Maintain suitable root-zone moisture and "
                    "avoid water stress, which can make plant symptoms harder to assess."
                ),
                "points": [
                    "Check soil moisture and water according to the crop's needs.",
                    "Avoid prolonged waterlogging and severe drought stress.",
                    "Do not rely on changing irrigation alone to control suspected viral symptoms.",
                    "If the virus may be spread by insects, manage those vectors using crop-specific advice.",
                ],
            },
            "pest": {
                "recommendation": (
                    "Use irrigation to maintain suitable plant health, but do not assume watering changes "
                    "will eliminate insects or mites. Some pests respond differently to moisture conditions."
                ),
                "points": [
                    "Keep moisture appropriate for the crop and soil type.",
                    "Avoid overwatering, which can stress roots and complicate diagnosis.",
                    "Inspect leaf undersides and growing tips as part of routine monitoring.",
                    "Choose pest-management measures based on the identified pest rather than irrigation alone.",
                ],
            },
            "unknown": {
                "recommendation": (
                    "Maintain appropriate soil moisture while confirming the cause of the leaf symptoms. "
                    "Overwatering and underwatering can both cause plant stress."
                ),
                "points": [
                    "Check the moisture in the root zone instead of relying only on the soil surface.",
                    "Check that pots, beds, or fields drain appropriately.",
                    "Adjust watering to the crop, soil type, temperature, and rainfall.",
                    "Compare affected and healthy plants and confirm the diagnosis before making major changes.",
                ],
            },
        },
    }

    topic_titles = {
        "fertilizer": "Fertilizer Guidance",
        "pesticide": "Pesticide & Disease Management",
        "irrigation": "Irrigation Methods",
    }

    
    selected = guidance[topic][category]

    detail = {
        "title": topic_titles[topic],
        "intro": (
            f"This guidance is based on the predicted category for {plant_name}: "
            f"{category_label}. A model prediction is a starting point, not a confirmed diagnosis."
        ),
        "recommendation": selected["recommendation"],
        "points": selected["points"],
    }
    
    products = []

    predicted = (
        record.predicted_class.strip()
        if record and record.predicted_class
        else ""
    )
    predicted_lower = predicted.lower()

    if predicted_lower.startswith("tomato"):
        crop = "tomato"
    elif predicted_lower.startswith("potato"):
        crop = "potato"
    elif predicted_lower.startswith("pepper"):
        crop = "pepper"
    else:
        crop = None

    if crop:
        if topic == "fertilizer":
            products = FERTILIZER_PRODUCTS_BY_CROP.get(crop, [])

        elif topic == "pesticide":
            products = PESTICIDE_PRODUCTS_BY_CROP.get(crop, [])

        elif topic == "irrigation":
            products = IRRIGATION_PRODUCTS_BY_CROP.get(crop, [])
    return render(request, "diagnosis/advisory.html", {
        "record": record,
        "detail": detail,
        "topic": topic,
        "disease": disease,
        "category_label": category_label,
        "model_status": model_artifacts_status(),
        "products": products,
    })