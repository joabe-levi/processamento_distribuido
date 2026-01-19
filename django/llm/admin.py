from .models import Llm
from django.contrib import admin


@admin.register(Llm)
class LlmAdmin(admin.ModelAdmin):
    list_display = ("title", "model_name", "tokens_used", "created_at")
    search_fields = ("title", "model_name")
    list_filter = ("model_name", "created_at")
    ordering = ("-created_at",)
