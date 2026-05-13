from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

router = DefaultRouter()
router.register(
    "managment-users-viewset", views.ManageruserViewSet, basename="managment-users"
)

urlpatterns = [
    path("managment-users/", views.ManageUserCL.as_view()),
    path("managment-users/<int:pk>/", views.ManageUserUPD.as_view()),
    # JWT token urls
    path("get-token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("token/verify/", TokenVerifyView.as_view(), name="token_verify"),
]


urlpatterns += router.urls
