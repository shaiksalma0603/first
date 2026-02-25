from django.urls import path
from .views import captain

urlpatterns = [
    path('captain/', captain),
]