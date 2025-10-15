from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .serializers import EnrollmentSerializer
from .models import Enrollment


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset=Enrollment.objects.all()
    serializer_class=EnrollmentSerializer
    permission_classes=[AllowAny]