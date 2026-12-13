from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("detect/", views.detect, name="detect"),
    path("results/<int:pk>/", views.results, name="results"),
    path("advisory/", views.advisory, name="advisory"),
    path("advisory/<int:pk>/", views.advisory, name="advisory_for_record"),
]
