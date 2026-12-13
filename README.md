# Plant Disease Identification via Explainable AI (XAI)
### A Hybrid Deep Learning & Visual Interpretability Architecture for Sustainable Agriculture

An end-to-end diagnostic web application built with **Django**, **TensorFlow/Keras**, and **Scikit-learn** that identifies plant leaf diseases, explains predictions visually using **Grad-CAM**, and provides targeted agricultural treatment recommendations.

---

## Overview & Problem Statement

Traditional crop disease detection relies on manual visual inspection, which is slow, subjective, and prone to misdiagnosis—often leading to excessive pesticide usage and crop loss. While standard deep learning models achieve high accuracy, they operate as opaque "black boxes." 

This system solves both challenges by pairing a **hybrid CNN + Random Forest ensemble** with **Grad-CAM visual explainability**, delivering transparent, verifiable diagnostics through an interactive dark-mode analytical dashboard.

---

## System Architecture & Inference Pipeline

```text
[Leaf Image Upload (JPG/PNG/WEBP)]
               │
               ▼
[Preprocessing & Validation] ──► Resized to 240x240 RGB + Normalized
               │
               ▼
[EfficientNetV2-B1 Backbone] ──► Extracts 4D spatial feature maps
               │
               ▼
[Global Spatial Mean-Pooling] ──► Converts feature maps into dense feature vectors
               │
               ▼
[Random Forest Classifier]   ──► Predicts disease class & confidence score
               │
               ├──► [Grad-CAM Engine] ──► Generates visual lesion heatmap overlay
               └──► [Advisory Engine] ──► Maps diagnosis to crop treatment & irrigation guidance
```

---

## Key Features

* **Diagnostic Overview Dashboard:** Displays system health, active model artifact verification (`efficientnetv2b1_backbone.keras`, `random_forest.joblib`, `labels.json`), total analyses run, and recent SQLite diagnostic logs.
* **Automated Leaf Inspection & Validation:** Handles local image uploads with strict file-type (`JPG`, `PNG`, `WEBP`) and size validation, paired with live image preview.
* **Hybrid Ensemble Inference (`diagnosis/services.py`):** Decouples deep representation learning (**EfficientNetV2-B1**) from tabular classification (**Random Forest**) to improve generalization across varying lighting conditions and reduce overfitting.
* **Explainable AI (Grad-CAM) Overlay:** Highlights the exact symptomatic regions on the leaf that influenced the classification, allowing users to verify model reasoning.
* **Actionable Agricultural Advisory:** Automatically surfaces disease-specific guidance across three pillars: **Nutrient & Fertilizer Management**, **Pest & Disease Control**, and **Irrigation Practices**.
* **Graceful Fallback Handling:** Explicitly detects and reports missing or mismatched model artifacts without crashing the inference pipeline.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Language** | Python 3.10 – 3.12 |
| **Deep Learning & ML** | TensorFlow / Keras (EfficientNetV2-B1), Scikit-learn (Random Forest), Pillow |
| **Explainability** | Grad-CAM (Gradient-weighted Class Activation Mapping) |
| **Backend & Database** | Django, SQLite |
| **Frontend** | HTML5, CSS3, JavaScript (Responsive Dark Analytical UI) |

---

## Project Structure

```text
├── diagnosis/                  # Core Django app (views, models, services.py inference engine)
├── models/                     # Model bundle directory
│   ├── efficientnetv2b1_backbone.keras
│   ├── random_forest.joblib
│   ├── labels.json
│   └── README.md               # Model artifact specifications
├── templates/                  # Dashboard, Upload, Diagnosis Report & Advisory UI
├── static/                     # Custom stylesheets and frontend assets
├── docs/                       # Application screenshots & Grad-CAM visual outputs
├── manage.py
└── requirements.txt
```

---

## Local Installation & Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Divya-shr/](https://github.com/Divya-shr/)<YOUR-REPO-NAME>.git
   cd <YOUR-REPO-NAME>
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure model artifacts**
   Place the trained artifacts inside the `models/` directory (ensure the backbone accepts `240x240` RGB inputs and aligns with the Random Forest spatial mean-pooled feature dimensions):
   * `models/efficientnetv2b1_backbone.keras`
   * `models/random_forest.joblib`
   * `models/labels.json`

5. **Run database migrations and start the server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
   Navigate to `http://127.0.0.1:8000/` in your browser.

---

## Dataset & Model Evaluation

* **Dataset:** Trained and evaluated on **14,384+ plant leaf images** spanning multiple crop species (Pepper, Potato, Tomato) and disease states.
* **Validation:** Verified across functional and edge-case test suites covering healthy leaves, diseased samples, corrupted/invalid image formats, and empty submissions.
