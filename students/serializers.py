from rest_framework import serializers
from .models import Student
from accounts.serializers import UserSerializer
from classes.models import Class

class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class_assigned_id = serializers.PrimaryKeyRelatedField(
        queryset=Class.objects.all(),
        source="class_assigned",
        write_only=True,
        required=False
    )
    class_assigned = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Student
        fields = [
            "id", "user", "matric_no", "department",
            "level", "class_assigned", "class_assigned_id"
        ]

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        from accounts.models import User

        user = User.objects.create_user(
            username=user_data["username"],
            email=user_data.get("email"),
            password=user_data["password"],
            first_name=user_data.get("first_name", ""),
            last_name=user_data.get("last_name", ""),
            role="student",
        )
        return Student.objects.create(user=user, **validated_data)

    def update(self, instance, validated_data):
        user_data = validated_data.pop("user", None)
        if user_data:
            user = instance.user
            if "password" in user_data:
                user.set_password(user_data.pop("password"))
            for attr, value in user_data.items():
                setattr(user, attr, value)
            user.save()

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
