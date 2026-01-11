from .views import *
from django.urls import path


urlpatterns = [
    path('user/', UserProfileViewSet.as_view({'get': 'list', 'post': 'create'}), name='user-list'),
    path('user/<int:pk>/', UserProfileViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='user-detail'),
    path('task/', TaskViewSet.as_view({'get': 'list', 'post': 'create'}), name='task-list'),
    path('task/<int:pk>/', TaskViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='task-detail')

]

