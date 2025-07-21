from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('tweet/new/', views.create_tweet, name='create_tweet'),
    path('tweet/<int:pk>/edit/', views.edit_tweet, name='edit_tweet'),
    path('tweet/<int:pk>/delete/', views.delete_tweet, name='delete_tweet'),
]
