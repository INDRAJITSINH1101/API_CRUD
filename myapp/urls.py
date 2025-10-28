from django.urls import path
from .views import PersonListAPIView, PersonDetailAPIView

urlpatterns = [
    path('persons/', PersonListAPIView.as_view()),
    path('persons/<int:pk>', PersonDetailAPIView.as_view()),
]
