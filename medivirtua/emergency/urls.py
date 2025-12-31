from django.urls import path
from . import views

urlpatterns = [
    path('trigger/', views.trigger, name='emergency_trigger'),
]
