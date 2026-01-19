from django.urls import path
from . import views

app_name = "llm"


urlpatterns = [
    path("generate_insight/", views.GenerateOverviewView.as_view(), name="generate-insight"),
    path("latest_insight/", views.LatestInsightView.as_view(), name="latest-insight"),
]
