from flask import Blueprint
from banking_importer import views


imports_bp = Blueprint(
    "banking_importer",
    __name__,
    url_prefix="/imports"
)

imports_bp.add_url_rule(
    "/start", view_func=views.ImportStartView.as_view("import_start")
)

imports_bp.add_url_rule(
    "/<import_id>/status/", view_func=views.ImportStatusView.as_view("import_status")
)


imports_bp.add_url_rule(
    "/health/",
    view_func=views.HealthView.as_view("health")
)
