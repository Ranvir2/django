from django.urls import path
from . import views

urlpatterns = [
    path('authentication/', views.auth ,  name='auth'),
    path('register/', views.register ,  name='register'),
    path('register-form/', views.registerForm, name='register-form')
]