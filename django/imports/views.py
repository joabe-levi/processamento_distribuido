import requests
from django.http import JsonResponse
from django.views import View
from django.views.generic import TemplateView

from .models import ImportJob
from .services import ImportService
from django.conf import settings


class DashboardView(TemplateView):
    template_name = "imports/dashboard.html"


class StartImportView(View):
    def post(self, request):
        try:
            job = ImportJob.objects.create(
                source="csv",
                status="PENDING",
            )

            ImportService.start_import(job)

            job.status = "RUNNING"
            job.save(update_fields=["status"])

            return JsonResponse({
                "import_id": str(job.id),
                "status": job.status,
            })

        except Exception as err:
            return JsonResponse({"error": str(err)}, status=500)


class ImportsStatusView(View):
    def get(self, request):
        jobs = ImportJob.objects.order_by("-created_at")[:20]
        data = []

        for job in jobs:
            try:
                r = requests.get(
                    f"{settings.FLASK_URL}imports/{job.id}/status",
                    timeout=2,
                )
                status_data = r.json()
            except Exception as err:
                print("erro:", err)
                status_data = {
                    "status": job.status,
                    "processed": 0,
                    "total": None,
                    "percent": None,
                }

            status = status_data.get("status", job.status)
            processed = status_data.get("processed", 0)
            total = status_data.get("total")
            percent = status_data.get("percent")
            duration = status_data.get("duration_seconds")

            if status != job.status:
                job.status = status
                job.save(update_fields=["status"])

            if percent is None:
                percent = 100 if status == "done" else 0

            data.append({
                "id": str(job.id),
                "status": status,
                "processed": processed,
                "total": total,
                "percent": percent,
                "duration_seconds": duration,
            })

        return JsonResponse(data, safe=False)
