from django.db import models
from staff.models import Staff

class Class(models.Model):
    name = models.CharField(max_length=100, unique=True)
    class_teacher = models.ForeignKey(
        Staff, on_delete = models.SET_NULL,
        null=True, blank=True,
        related_name="classes"
    )

    def _str_(self):
        return self.name
