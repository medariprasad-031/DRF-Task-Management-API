from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import register_user
from .views import login_user

from .views import (
    TaskViewSet,
    TaskListGenericView,
    TaskCreateGenericView,
    TaskDetailGenericView,
    TaskUpdateGenericView,
    TaskDeleteGenericView,
    TaskListMixinView,
    TaskCreateMixinView,
    TaskDetailMixinView,
    TaskUpdateMixinView,
    TaskDeleteMixinView,
)


router = DefaultRouter()
router.register('tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('generic/tasks/', TaskListGenericView.as_view(), name='generic_task_list'),
    path('generic/tasks/create/',TaskCreateGenericView.as_view(),name='generic_task_create'),
    path('generic/tasks/<int:pk>/',TaskDetailGenericView.as_view(),name='generic_task_detail'),
    path('generic/tasks/<int:pk>/update/',TaskUpdateGenericView.as_view(),name='generic_task_update'),
    path('generic/tasks/<int:pk>/delete/',TaskDeleteGenericView.as_view(),name='generic_task_delete'),
    path('mixin/tasks/', TaskListMixinView.as_view(), name='mixin_task_list'),
    path('mixin/tasks/create/', TaskCreateMixinView.as_view(), name='mixin_task_create'),
    path('mixin/tasks/<int:pk>/',TaskDetailMixinView.as_view(),name='mixin_task_detail'),
    path('mixin/tasks/<int:pk>/update/',TaskUpdateMixinView.as_view(),name='mixin_task_update'),
    path('mixin/tasks/<int:pk>/delete/',TaskDeleteMixinView.as_view(),name='mixin_task_delete'),
    path('register/', register_user, name='register_user'),
    path('login/', login_user, name='login_user'),
    path('', include(router.urls)),
]

