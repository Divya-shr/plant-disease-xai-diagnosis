# Verdant.AI — Explainable Plant Disease Identification

A dark green Django prototype for the four requested pages:
1. Dashboard
2. Disease detection / image upload
3. Diagnosis results
4. Disease advisory (the project's Page 5)

## What works now
- Django pages and navigation
- SQLite diagnosis history
- JPG / PNG / WEBP image validation and file-size checks
- Local media upload and preview
- Results page that explicitly reports when model artifacts are missing
- Generic conservative advisory content
- Responsive dark AI dashboard styling

## What is not yet implemented/verified
- The trained EfficientNetV2-B1 backbone and Random Forest are not included.
- Predictions will not be generated until compatible model artifacts are supplied.
- XAI is a prototype feature-importance-weighted activation visualization, not a causal explanation. It appears only if the configured artifacts support it.
- Advisory content is a general starter knowledge base, not verified disease-specific treatment advice.
- This scaffold has not been evaluated for production security or model performance.

## Setup

Python 3.10–3.12 is recommended. TensorFlow version support depends on your OS/Python combination.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Model bundle interface

See `models/README.md` and `diagnosis/services.py`. Expected artifacts:
- `models/efficientnetv2b1_backbone.keras`
- `models/random_forest.joblib`
- `models/labels.json`

The backbone should accept 240x240 RGB inputs and return a 4D spatial feature map. The Random Forest should be trained on spatially mean-pooled features produced by the same backbone and preprocessing. The label mapping must match the classifier's class encoding. Ensure your training pipeline matches exactly before enabling inference.

## Security notes before deployment
- Replace `SECRET_KEY`, set `DEBUG=False`, configure `ALLOWED_HOSTS`, and use a production web server.
- Add authentication and access control if uploads/history are sensitive.
- Configure upload storage, retention, rate limits, malware scanning, and HTTPS.
- Never expose arbitrary model files or untrusted pickle/joblib artifacts; loading them can execute code.
