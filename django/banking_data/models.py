from django.db import models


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
        
    def __str__(self):
        return f"BankingData {self.id} from Import {self.import_id}"
