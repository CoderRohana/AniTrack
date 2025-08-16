# tracker/urls.py
from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('add/', views.add_anime, name='add_anime'),
    path('edit/<int:anime_id>/', views.edit_anime, name='edit_anime'),
    path('delete/<int:anime_id>/', views.delete_anime, name='delete_anime'),
    path('to-watch/', views.to_watch, name='to_watch'),
]