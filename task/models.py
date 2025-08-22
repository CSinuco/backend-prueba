from django.db import models

# Create your models here.

class Task(models.Model):
    marca = models.CharField(max_length=200)
    titular = models.CharField(max_length=200)
    state = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)