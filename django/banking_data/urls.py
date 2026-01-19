from django.urls import path
from . import views

app_name = "banking-data"


urlpatterns = [
    path("list/", views.BankingDataListView.as_view(), name="list"),
    path("education_stats/", views.EducationStatsView.as_view(), name="education-stats"),
    path("age_buckets/", views.AgeBucketStatsView.as_view(), name="age-buckets"),
]
