from django.db import models
from django.conf import settings

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    matric_no = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    level = models.CharField(max_length=20)  # e.g., "100", "200"

    def __str__(self):
        return f"{self.user.username} - {self.matric_no}"
