from rest_framework.routers import DefaultRouter

from .views import AdminAssessmentViewSet

router = DefaultRouter()
router.register(r"admin/modify", AdminAssessmentViewSet, basename="admin-assessments")

urlpatterns = router.urls
