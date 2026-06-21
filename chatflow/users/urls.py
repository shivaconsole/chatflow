from django.urls import path
from .views import RegisterView, ProfileView, UserSearchView, OnlineView, OfflineView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView, 
)


urlpatterns = [
    path(
        'register/',
        RegisterView.as_view(),
        name='register'
    ),

    path(
        'login/',
        TokenObtainPairView.as_view(),
        name='login'
    ),

    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),
    path('profile/', ProfileView.as_view(),
        name='profile'),
    path(
    'search/',
    UserSearchView.as_view(),
    name='user-search'),
    path(
    'presence/online/',
    OnlineView.as_view(),
    name='online'),

    path(
    'presence/offline/',
    OfflineView.as_view(),
    name='offline'),


]
