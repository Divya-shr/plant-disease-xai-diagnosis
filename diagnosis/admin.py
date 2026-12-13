from django.contrib import admin
from .models import Diagnosis

@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    list_display = ("id", "predicted_class", "model_status", "created_at")
    list_filter = ("model_status", "created_at")
    search_fields = ("predicted_class",)
