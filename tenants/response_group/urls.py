from rest_framework.routers import DefaultRouter
from .views import ResponseGroupView

router = DefaultRouter()

router.register(r"group",ResponseGroupView,basename="tenant-group_type")


urlpatterns = router.urls