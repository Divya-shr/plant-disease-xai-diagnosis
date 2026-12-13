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
