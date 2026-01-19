import uuid
from django.db import models

from . import choices


class ImportJob(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    source = models.CharField(max_length=50)
    status = models.CharField(
        max_length=20, choices=choices.Status.choices, default=choices.Status.PENDING,
    )

    total_rows = models.IntegerField(default=0)
    processed_rows = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = "import_jobs"
        ordering = ["-created_at"]

    def progress_percent(self):
        if self.total_rows == 0:
            return 0
        return int((self.processed_rows / self.total_rows) * 100)


class BankingData(models.Model):
    import_id = models.UUIDField()

    age = models.IntegerField(null=True)
    job = models.CharField(max_length=50, null=True)
    marital = models.CharField(max_length=20, null=True)
    education = models.CharField(max_length=50, null=True)
    default = models.CharField(max_length=10, null=True)
    housing = models.CharField(max_length=10, null=True)
    loan = models.CharField(max_length=10, null=True)

    contact = models.CharField(max_length=20, null=True)
    month = models.CharField(max_length=10, null=True)
    day_of_week = models.CharField(max_length=10, null=True)

    duration = models.IntegerField(null=True)
    campaign = models.IntegerField(null=True)
    pdays = models.IntegerField(null=True)
    previous = models.IntegerField(null=True)
    poutcome = models.CharField(max_length=20, null=True)

    emp_var_rate = models.DecimalField(max_digits=4, decimal_places=2, null=True)
    cons_price_idx = models.DecimalField(max_digits=6, decimal_places=3, null=True)
    cons_conf_idx = models.DecimalField(max_digits=4, decimal_places=1, null=True)
    euribor3m = models.DecimalField(max_digits=4, decimal_places=2, null=True)
    nr_employed = models.DecimalField(max_digits=6, decimal_places=1, null=True)

    y = models.BooleanField()
    created_at = models.DateTimeField()

    class Meta:
        db_table = "banking_data"
        managed = False
