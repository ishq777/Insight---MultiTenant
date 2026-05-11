from rest_framework.routers import DefaultRouter

from .views import PublicAssessmentViewSet

router = DefaultRouter()
router.register(r"admin/modify", PublicAssessmentViewSet, basename="public-assessments")

urlpatterns = router.urls
