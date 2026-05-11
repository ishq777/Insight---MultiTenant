from rest_framework.routers import DefaultRouter
from .views import AdminAssessmentViewSet, TenantAssessmentViewSet

router = DefaultRouter()

router.register(r"admin/modify",AdminAssessmentViewSet,basename="admin-assessments")
router.register(r"tenant/modify",TenantAssessmentViewSet,basename="tenant-assessments")

urlpatterns = router.urls