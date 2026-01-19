from django.db import models


class Llm(models.Model):
    import_id = models.UUIDField(null=True, blank=True)
    
    title = models.CharField(max_length=200)
    content = models.TextField()

    model_name = models.CharField(max_length=100)
    tokens_used = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "llm_insights"

    def __str__(self):
        return self.title

