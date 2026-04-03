from django.shortcuts import render
from .serializers import ManagmentUserSerializers, ManagmentUserDetailsSerializers
from .models import ManagmentUsers, ManagmentUserDetails
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet

# Create your views here.


# concreate + combines


class ManageUserCL(ListCreateAPIView):
    queryset = ManagmentUsers.objects.all()
    serializer_class = ManagmentUserSerializers


class ManageUserUPD(RetrieveUpdateDestroyAPIView):
    queryset = ManagmentUsers.objects.all()
    serializer_class = ManagmentUserSerializers


class ManageruserViewSet(ModelViewSet):
    queryset = ManagmentUsers.objects.all()
    serializer_class = ManagmentUserSerializers
