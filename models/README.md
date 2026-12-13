# Model artifacts

Predictions remain disabled until you provide a compatible trained model bundle.

Required files:
- `efficientnetv2b1_backbone.keras`
- `random_forest.joblib`
- `labels.json`

The backbone must output a spatial feature map from a 240x240 RGB image. The Random Forest must be trained on the mean-pooled feature vectors from that exact backbone and preprocessing pipeline. `labels.json` must map classifier output indices to class names.

Do not use a random or untrained model for project evaluation. Record dataset split strategy, preprocessing, training configuration, model version, and held-out test metrics in your report. Keep model files out of public repositories unless licensing permits.
