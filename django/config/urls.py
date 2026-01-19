from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView


urlpatterns = [
    path(
        "",
        RedirectView.as_view(
            url="imports/dashboard/",
            permanent=False
        ),
    ),
    path("admin/", admin.site.urls),
    path("imports/", include("imports.urls")),
    path("api/", include("banking_data.urls")),
    path("llm/", include("llm.urls")),
]
