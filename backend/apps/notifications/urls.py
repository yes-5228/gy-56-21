from rest_framework.routers import DefaultRouter

from .views import TravelNoticeViewSet, NoticeTemplateViewSet

router = DefaultRouter()
router.register("", TravelNoticeViewSet, basename="travel-notice")
router.register("templates", NoticeTemplateViewSet, basename="notice-template")

urlpatterns = router.urls
