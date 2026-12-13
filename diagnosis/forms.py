from django import forms
from PIL import Image, UnidentifiedImageError
from django.conf import settings
from .models import Diagnosis

class LeafUploadForm(forms.ModelForm):
    class Meta:
        model = Diagnosis
        fields = ["image"]
        widgets = {"image": forms.ClearableFileInput(attrs={
            "accept": "image/png,image/jpeg,image/webp",
            "class": "file-input",
            "data-file-input": "true",
        })}

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if not image:
            raise forms.ValidationError("Choose a leaf image before analyzing.")
        if image.size > settings.MAX_UPLOAD_MB * 1024 * 1024:
            raise forms.ValidationError(f"File is too large. Maximum size is {settings.MAX_UPLOAD_MB} MB.")
        try:
            image.file.seek(0)
            with Image.open(image.file) as im:
                if im.format not in {"JPEG", "PNG", "WEBP"}:
                    raise forms.ValidationError("Use a JPG, PNG, or WEBP image.")
                im.verify()
            image.file.seek(0)
        except (UnidentifiedImageError, OSError, ValueError):
            raise forms.ValidationError("This file is not a valid image.")
        return image
