from django.http import JsonResponse
from django.db.models import Value, CharField
from django.core.paginator import Paginator
from django.views import View
from django.db.models import Count, Sum, Case, When, IntegerField

from .models import BankingData


class BankingDataListView(View):
    def get(self, request):
        page_number = request.GET.get("page", 1)
        per_page = 20

        qs = BankingData.objects.order_by("-id").values(
            "age", "job", "education", "y"
        )

        paginator = Paginator(qs, per_page)
        page = paginator.get_page(page_number)

        return JsonResponse({
            "results": list(page.object_list),
            "page": page.number,
            "pages": paginator.num_pages,
            "total": paginator.count,
            "has_next": page.has_next(),
            "has_previous": page.has_previous(),
        })


class EducationStatsView(View):
    def get(self, request):
        qs = BankingData.objects.values(
            "education"
        ).annotate(
            total=Count("id"),
            success=Sum(
                Case(
                    When(y=True, then=1),
                    default=0,
                    output_field=IntegerField(),
                )
            )
        ).order_by("-total")

        return JsonResponse(list(qs), safe=False)


class AgeBucketStatsView(View):
    def get(self, request):
        qs = BankingData.objects.annotate(
            age_range=Case(
                When(age__lt=25, then=Value("Menos de 25")),
                When(age__gte=25, age__lte=34, then=Value("25–34")),
                When(age__gte=35, age__lte=44, then=Value("35–44")),
                When(age__gte=45, age__lte=54, then=Value("45–54")),
                When(age__gte=55, then=Value("55+")),
                output_field=CharField(),
            )
        ).values("age_range").annotate(
            total=Count("id"),
            success=Sum(
                Case(
                    When(y=True, then=1),
                    default=0,
                    output_field=IntegerField(),
                )
            ),
        ).order_by("age_range")

        data = [
            {
                "age_range": row["age_range"],
                "conversion": round((row["success"] / row["total"]) * 100, 1)
                if row["total"] else 0,
            }
            for row in qs
        ]

        return JsonResponse(data, safe=False)
