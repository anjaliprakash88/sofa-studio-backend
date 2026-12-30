from django.urls import path

from rest_framework_simplejwt.views import (
    TokenRefreshView,
)

from .views import (
    AdminLoginView,
    AdminLogoutView,
)


urlpatterns = [
    path(
        'admin/login/',
        AdminLoginView.as_view(),
        name='admin-login'
    ),

    path(
        'admin/logout/',
        AdminLogoutView.as_view(),
        name='admin-logout'
    ),

    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token-refresh'
    ),
]