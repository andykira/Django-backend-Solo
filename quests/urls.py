from rest_framework.routers import DefaultRouter
from .views import QuestViewSet

router = DefaultRouter()
router.register('', QuestViewSet, basename='quests')

urlpatterns = router.urls