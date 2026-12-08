
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('application/', views.application, name='application'),
    path('success/', views.success, name='success'),
]