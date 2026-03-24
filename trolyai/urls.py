from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('thanhtoan/', views.thanhtoan, name='thanhtoan'),
    path('register/', views.register, name='register'),
]
