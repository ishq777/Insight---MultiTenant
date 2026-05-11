from rest_framework.routers import DefaultRouter

from .views import PublicCompetencyViewSet

router = DefaultRouter()
router.register(r"admin/modify", PublicCompetencyViewSet, basename="public-competencies")

urlpatterns = router.urls
