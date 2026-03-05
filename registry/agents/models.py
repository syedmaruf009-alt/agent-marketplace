# Create your models here.
from django.db import models

class Agent(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()
    capabilities = models.JSONField()
    endpoint_url = models.URLField(unique=True)
    status = models.CharField(max_length=20, default="active")

    def __str__(self):
        return self.name