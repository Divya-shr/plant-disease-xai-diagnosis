from django.db import models

class Diagnosis(models.Model):
    image = models.ImageField(upload_to="leaf_uploads/%Y/%m/")
    predicted_class = models.CharField(max_length=160, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    model_status = models.CharField(max_length=32, default="not_configured")
    explanation_image = models.ImageField(upload_to="explanations/%Y/%m/", blank=True, null=True)
    advisory_text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Diagnosis #{self.pk} — {self.predicted_class or self.model_status}"
