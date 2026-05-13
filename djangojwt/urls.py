from django.urls import path, include
from . import views
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("login/", views.CustomLoginView.as_view(), name="custom_login"),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
