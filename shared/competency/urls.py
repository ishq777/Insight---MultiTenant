from rest_framework.routers import DefaultRouter
from .views import (AdminCompetencyViewSet,TenantCompetencyViewSet,)

router = DefaultRouter()

router.register(r"admin/modify",AdminCompetencyViewSet,basename="admin-competencies")

router.register( r"tenant/modify",TenantCompetencyViewSet,basename="tenant-competencies")

urlpatterns = router.urls