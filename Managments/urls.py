from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("managment-users-viewset", views.ManageruserViewSet, basename="managment-users")

urlpatterns = [
    path("managment-users/", views.ManageUserCL.as_view()),
    path("managment-users/<int:pk>/", views.ManageUserUPD.as_view()),
]


urlpatterns += router.urls
