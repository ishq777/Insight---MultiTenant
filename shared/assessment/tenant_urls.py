from rest_framework.routers import DefaultRouter

from .views import TenantAssessmentViewSet

router = DefaultRouter()
router.register(r"tenant/modify", TenantAssessmentViewSet, basename="tenant-assessments")

urlpatterns = router.urls
