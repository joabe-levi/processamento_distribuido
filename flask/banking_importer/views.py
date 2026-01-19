from flask import request, jsonify
from flask.views import MethodView

from .services.import_service import ImportService
from .services.progress_service import ProgressService


class ImportStartView(MethodView):
    def post(self):
        payload = request.json

        ImportService.start(
            import_id=payload["import_id"],
            source=payload["source"],
            params=payload.get("params", {})
        )

        return jsonify({"status": "started"}), 202


class ImportStatusView(MethodView):
    def get(self, import_id):
        status = ProgressService.get_status(import_id)
        return jsonify(status), 200


class HealthView(MethodView):
    def get(self):
        return jsonify({"status": "ok"}), 200
