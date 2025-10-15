from django.db import models
from classes.models import Class
from staff.models import Staff

class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    assigned_class = models.ForeignKey(
        Class, on_delete=models.CASCADE, related_name="courses"
    )
    teacher = models.ForeignKey(
        Staff, on_delete=models.SET_NULL, null=True, blank=True, related_name="courses"
    )
    description=models.TextField(blank=True)

    def __str__(self):
        return f"{self.name}({self.code})"