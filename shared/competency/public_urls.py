from rest_framework.routers import DefaultRouter

from .views import AdminCompetencyViewSet

router = DefaultRouter()
router.register(r"admin/modify", AdminCompetencyViewSet, basename="admin-competencies")

urlpatterns = router.urls
