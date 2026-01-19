import requests
from decouple import config
from django.conf import settings
from urllib.parse import urljoin


class ImportService:
    BASE_URL = config("FLASK_URL", default="http://localhost:5000")

    @staticmethod
    def start_import(import_job) -> dict:
        base = settings.FLASK_URL.rstrip("/") + "/"  # garante formato
        url = urljoin(base, "imports/start")         # <-- SEM barra final

        payload = {
            "import_id": str(import_job.id),
            "source": import_job.source,
            "params": {"url": "https://s3.amazonaws.com/aml-sample-data/banking.csv"},
        }

        response = requests.post(url, json=payload, timeout=15)
        response.raise_for_status()
        return response.json()

    def get_status(import_id):
        url = f"{ImportService.BASE_URL}/imports/{import_id}/status"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
 