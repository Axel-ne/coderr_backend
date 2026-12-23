from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    type = models.CharField(
        max_length=20,
        choices=[
            ("business", "Business"),
            ("customer", "Customer"),
        ],
    ),      

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    location = models.CharField(max_length=20)
    tel = models.CharField(max_length=20)
    description = models.CharField(max_length=500)
    working_hours = models.CharField(max_length=100)