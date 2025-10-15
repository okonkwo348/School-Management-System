from .views import ClassViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("classes", ClassViewSet)

urlpatterns = router.urls