from django.db.models import Count
from django.db.models import Q

from banking_data.models import BankingData


class BankingDataSummaryService:

    @staticmethod
    def build():
        total = BankingData.objects.count()

        conversion_rate = BankingData.objects.filter(y=True).count() / total * 100 if total else 0

        by_education = BankingData.objects.values(
            "education"
        ).annotate(
            total=Count("id"),
            converted=Count("id", filter=Q(y=True))
        ).order_by("-total")

        by_age = BankingData.objects.values(
            "age"
        ).annotate(
            total=Count("id")
        ).order_by("age")

        return {
            "total_records": total,
            "conversion_rate": round(conversion_rate, 2),
            "education_distribution": list(by_education),
            "age_distribution": list(by_age),
        }
