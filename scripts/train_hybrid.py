
import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import tensorflow as tf

from PIL import Image
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split

IMAGE_SIZE = 240
BATCH_SIZE = 8
SEED = 42

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

tf.keras.utils.set_random_seed(SEED)


def discover_dataset(root):
    root = Path(root).resolve()

    if not root.is_dir():
        raise FileNotFoundError(f"Dataset not found: {root}")

    classes = []

    for folder in sorted(root.iterdir()):
        if not folder.is_dir():
            continue

        images = sorted(
            p for p in folder.iterdir()
            if p.is_file() and p.suffix.lower() in EXTENSIONS
        )

        if images:
            classes.append((folder.name, images))

    if len(classes) < 2:
        raise ValueError(
            "Expected class folders containing images directly "
            "inside the dataset directory. Check your dataset layout."
        )

    paths, labels = [], []

    print("\nDataset classes:")

    for class_name, images in classes:
        print(f"  {class_name}: {len(images)} images")

        paths.extend(str(p) for p in images)
        labels.extend([class_name] * len(images))

    class_names = sorted(set(labels))

    counts = {name: labels.count(name) for name in class_names}

    if min(counts.values()) < 2:
        raise ValueError("Every class needs at least two images.")

    print(f"\nTotal images: {len(paths)}")
    print(f"Total classes: {len(class_names)}")

    return np.asarray(paths), np.asarray(labels), class_names


def load_image(path):
    with Image.open(path) as image:
        image = image.convert("RGB")
        image = image.resize(
            (IMAGE_SIZE, IMAGE_SIZE),
            Image.Resampling.BILINEAR,
        )
        return np.asarray(image, dtype=np.float32)


def extract_features(paths, backbone):
    outputs = []

    for start in range(0, len(paths), BATCH_SIZE):
        batch_paths = paths[start:start + BATCH_SIZE]

        try:
            batch = np.stack(
                [load_image(p) for p in batch_paths]
            )
        except Exception as exc:
            raise RuntimeError(
                f"Could not read an image in batch starting at "
                f"{start}: {exc}"
            ) from exc

        # Backbone output: (batch, height, width, channels).
        feature_maps = backbone(batch, training=False).numpy()

        # Must match the Django inference implementation.
        pooled = np.mean(feature_maps, axis=(1, 2))
        outputs.append(pooled.astype(np.float32))

        completed = min(start + len(batch_paths), len(paths))
        print(
            f"\rExtracted {completed}/{len(paths)}",
            end="",
            flush=True,
        )

    print()

    return np.concatenate(outputs, axis=0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dataset",
        default="dataset",
        help="Folder containing one subfolder per disease class",
    )
    parser.add_argument(
        "--test-size",
        type=float,
        default=0.20,
    )
    args = parser.parse_args()

    if not 0.10 <= args.test_size <= 0.40:
        raise ValueError("--test-size must be between 0.10 and 0.40.")

    paths, labels, class_names = discover_dataset(args.dataset)

    # Use a stable integer mapping for classifier outputs.
    label_to_index = {
        name: index for index, name in enumerate(class_names)
    }
    y = np.asarray(
        [label_to_index[name] for name in labels],
        dtype=np.int64,
    )

    train_paths, test_paths, y_train, y_test = train_test_split(
        paths,
        y,
        test_size=args.test_size,
        random_state=SEED,
        stratify=y,
    )

    print("\nLoading EfficientNetV2-B1 ImageNet weights...")
    backbone = tf.keras.applications.EfficientNetV2B1(
        weights="imagenet",
        include_top=False,
        pooling=None,
        input_shape=(IMAGE_SIZE, IMAGE_SIZE, 3),
        include_preprocessing=True,
    )
    backbone.trainable = False

    print("\nExtracting training features...")
    X_train = extract_features(train_paths, backbone)

    print("\nExtracting test features...")
    X_test = extract_features(test_paths, backbone)

    print("Feature shape:", X_train.shape)

    if X_train.shape[1] != X_test.shape[1]:
        raise RuntimeError("Feature dimensions do not match.")

    print("\nTraining Random Forest...")
    classifier = RandomForestClassifier(
        n_estimators=200,
        random_state=SEED,
        n_jobs=-1,
        class_weight="balanced_subsample",
        max_features="sqrt",
    )
    classifier.fit(X_train, y_train)

    predictions = classifier.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    report = classification_report(
        y_test,
        predictions,
        labels=list(range(len(class_names))),
        target_names=class_names,
        output_dict=True,
        zero_division=0,
    )

    results = {
        "accuracy": float(accuracy),
        "train_images": int(len(y_train)),
        "test_images": int(len(y_test)),
        "classes": class_names,
        "classification_report": report,
        "confusion_matrix": confusion_matrix(
            y_test,
            predictions,
            labels=list(range(len(class_names))),
        ).tolist(),
        "split": {
            "method": "stratified random image-level split",
            "test_size": args.test_size,
            "random_state": SEED,
        },
        "limitations": [
            "EfficientNetV2-B1 uses frozen ImageNet weights.",
            "The backbone has not been fine-tuned on plant diseases.",
            "Image-level splitting may overestimate performance "
            "if duplicate or related images cross split boundaries.",
        ],
    }

    root = Path(__file__).resolve().parent.parent
    models_dir = root / "models"
    reports_dir = root / "reports"

    models_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    # Save to temporary files first, then replace final files.
    # Existing model files are not deleted before successful training.
    temp_backbone = models_dir / "backbone.tmp.keras"
    temp_classifier = models_dir / "classifier.tmp.joblib"
    temp_labels = models_dir / "labels.tmp.json"
    temp_report = reports_dir / "evaluation.tmp.json"

    backbone.save(temp_backbone)
    joblib.dump(classifier, temp_classifier, compress=3)

    temp_labels.write_text(
        json.dumps(class_names, indent=2),
        encoding="utf-8",
    )

    temp_report.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8",
    )

    # Basic artifact checks before publishing the bundle.
    loaded_classifier = joblib.load(temp_classifier)

    if not np.array_equal(
        loaded_classifier.classes_,
        np.arange(len(class_names)),
    ):
        raise RuntimeError("Classifier classes do not match labels.json.")

    check_backbone = tf.keras.models.load_model(
        temp_backbone,
        compile=False,
    )
    sample = np.zeros(
        (1, IMAGE_SIZE, IMAGE_SIZE, 3),
        dtype=np.float32,
    )
    feature_map = check_backbone(sample, training=False).numpy()
    pooled = feature_map.mean(axis=(1, 2))

    if pooled.shape[1] != loaded_classifier.n_features_in_:
        raise RuntimeError("Backbone/classifier feature dimensions mismatch.")

    if not np.isfinite(pooled).all():
        raise RuntimeError("Backbone produced non-finite features.")

    (models_dir / "efficientnetv2b1_backbone.keras").unlink(
        missing_ok=True
    )
    temp_backbone.replace(
        models_dir / "efficientnetv2b1_backbone.keras"
    )
    temp_classifier.replace(models_dir / "random_forest.joblib")
    temp_labels.replace(models_dir / "labels.json")
    temp_report.replace(reports_dir / "evaluation.json")

    print("\nTraining completed.")
    print(f"Held-out accuracy: {accuracy:.4f}")
    print("\nPer-class metrics:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=list(range(len(class_names))),
            target_names=class_names,
            zero_division=0,
        )
    )
    print(f"Artifacts saved in: {models_dir}")
    print(f"Evaluation saved in: {reports_dir / 'evaluation.json'}")
    print("Bundle compatibility checks passed.")
    print("Django inference remains disabled until its own checks pass.")


if __name__ == "__main__":
    main()
