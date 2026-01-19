# imports/urls.py
from django.urls import path
from . import views

app_name = "imports"

urlpatterns = [
    path("dashboard/", views.DashboardView.as_view(), name="dashboard"),
    path("start/", views.StartImportView.as_view()),
    path("status/",  views.ImportsStatusView.as_view(), name="imports-status"),
]
