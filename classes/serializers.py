from rest_framework import serializers
from .models import Class
from staff.serializers import StaffSerializer

class ClassSerializer(serializers.ModelSerializer):
    class_teacher = StaffSerializer(read_only=True)
    class_teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=StaffSerializer.Meta.model.objects.all(),
        source =  "class_teacher",
        write_only = True
    )

    class Meta:
        model = Class
        fields = ["id", "name", "class_teacher", "class_teacher_id"]