from rest_framework import serializers 
from .models import Staff
from accounts.serializers import UserSerializer
from accounts.models import User

class StaffSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Staff
        fields = ["id", "user", "staff_id", "department"]

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        user = User.objects.create_user(
            username=user_data["username"],
            email = user_data.get("email"),
            password = user_data["password"],
            first_name = user_data.get("first_name", ""),
            last_name = user_data.get("last_name", ""),
            role = "staff"

        )

        staff = Staff.objects.create(user=user, **validated_data)

        return staff
    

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