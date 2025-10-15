from rest_framework import serializers
from .models import Course
from staff.serializers import StaffSerializer
from classes.serializers import ClassSerializer

class CourseSerialier(serializers.ModelSerializer):
   
    class Meta:
        model=Course
        fields=['id', 'name', 'code', 'assigned_class', 'teacher', 'description']