from rest_framework import routers
from task.api import TaskViewSet

router = routers.DefaultRouter()
router.register('api/tasks', TaskViewSet, basename='task')

urlpatterns = router.urls