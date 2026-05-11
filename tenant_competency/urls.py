from rest_framework.routers import DefaultRouter

from .views import TenantCompetencyViewSet

router = DefaultRouter()
router.register(r"tenant/modify", TenantCompetencyViewSet, basename="tenant-competencies")

urlpatterns = router.urls
