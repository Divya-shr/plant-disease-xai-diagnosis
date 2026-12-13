from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Diagnosis",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("image", models.ImageField(upload_to="leaf_uploads/%Y/%m/")),
                ("predicted_class", models.CharField(blank=True, max_length=160)),
                ("confidence", models.FloatField(blank=True, null=True)),
                ("model_status", models.CharField(default="not_configured", max_length=32)),
                ("explanation_image", models.ImageField(blank=True, null=True, upload_to="explanations/%Y/%m/")),
                ("advisory_text", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
