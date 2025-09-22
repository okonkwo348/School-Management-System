from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User (AbstractUser):
    ROLE=(
        ('admin','Admin'),
        ('stuff','Stuff'),
        ('student','Student')
    )

    role=models.CharField(max_length=20, choices=ROLE, default='student')

    def __str__(self):
        return f"{self.username} ({self.role})"