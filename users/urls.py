from django.urls import path
from .views import register, login,dashboard,add_subject

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('dashboard/',dashboard),
    path('add-subject/',add_subject),
]