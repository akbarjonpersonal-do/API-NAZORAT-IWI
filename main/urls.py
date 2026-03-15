from django.urls import path
from .views import *

urlpatterns = [
    path('mijoz/', MijozListAPIView.as_view()),
]