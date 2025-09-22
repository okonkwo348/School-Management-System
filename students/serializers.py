from rest_framework import serializers
from .models import Student
from accounts.serializers import UserSerializer

class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer()   # nested serializer

    class Meta:
        model = Student
        fields = ["id", "user", "matric_no", "department", "level"]

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        from accounts.models import User

        user = User.objects.create_user(
            username=user_data["username"],
            email=user_data.get("email"),
            password=user_data["password"],
            first_name=user_data.get("first_name", ""),
            last_name=user_data.get("last_name", ""),
            role="student",   # force role
        )

        student = Student.objects.create(user=user, **validated_data)
        return student
