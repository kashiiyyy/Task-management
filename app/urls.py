from django.urls import path
from .views import (
    TaskListCreateAPIView,
    TaskDetailAPIView,
    RegisterAPIView
)

urlpatterns = [

    path('register/', RegisterAPIView.as_view()),

    path('Tasks/', TaskListCreateAPIView.as_view()),

    path('Tasks/', TaskDetailAPIView.as_view()),

]