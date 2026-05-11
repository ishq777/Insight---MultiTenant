from rest_framework.routers import DefaultRouter
from .views import ResponseTypeView

router = DefaultRouter()

router.register(r"type",ResponseTypeView,basename="admin-competencies")


urlpatterns = router.urls