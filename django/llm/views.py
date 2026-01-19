from django.http import JsonResponse
from django.views import View

from .services.llm_service import LLMOverviewService
from banking_data.models import BankingData
from .models import Llm


class GenerateOverviewView(View):

    def post(self, request):
        try:
            if not BankingData.objects.exists():
                raise ValueError("Não há dados bancários disponíveis para gerar o overview.")
                
            insight = LLMOverviewService().generate_overview()

            return JsonResponse({
                "id": str(insight.id),
                "title": insight.title,
                "content": insight.content,
                "model_name": insight.model_name,
                "tokens_used": insight.tokens_used,
                "created_at": insight.created_at.strftime("%d/%m/%Y %H:%M"),
            })

        except Exception as err:
            return JsonResponse({"error": str(err)}, status=500)


class LatestInsightView(View):
    def get(self, request):
        insight = Llm.objects.order_by("-created_at").first()

        if not insight:
            return JsonResponse(
                {"has_insight": False},
                status=200
            )

        return JsonResponse({
            "has_insight": True,
            "title": insight.title,
            "content": insight.content,
            "model_name": insight.model_name,
            "tokens_used": insight.tokens_used,
            "created_at": insight.created_at.strftime("%d/%m/%Y %H:%M"),
        })
