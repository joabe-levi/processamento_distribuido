from django.db import models


class Status(models.TextChoices):
    PENDING = "PENDING", "PENDING"
    RUNNING = "RUNNING", "RUNNING"
    DONE = "DONE", "DONE"
    FAILED = "FAILED", "FAILED"
