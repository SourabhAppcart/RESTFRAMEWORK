from django.shortcuts import render
from django.http import JsonResponse
from .models import Employee, EmployeeDetails, Student, StudentDetails, AccountUsers
from .serializers import EmployeeSerializer, StudentSerializer, AccountUserSerializer
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    ListModelMixin,
    CreateModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
)

# Create your views here.


def test_api(request):
    return JsonResponse({"message": "DRF Working"})


def employee_list(request):
    employees = Employee.objects.all()
    print(employees)
    serializer = EmployeeSerializer(employees, many=True)
    return JsonResponse(serializer.data, safe=False)


@api_view(["POST"])
def create_employee(request):
    seri = EmployeeSerializer(data=request.data)

    if seri.is_valid():
        seri.save()
        return JsonResponse(seri.data, status=200)

    return JsonResponse(seri.errors, status=400)


class EmployeeAPIVIEW(APIView):
    def get(self, request):
        employees = Employee.objects.all()
        seri = EmployeeSerializer(employees, many=True)
        return Response(seri.data)

    def post(self, request):
        seri = EmployeeSerializer(data=request.data)

        if seri.is_valid():
            seri.save()
            return Response(seri.data, status=201)
        return Response(seri.errors, status=400)  # Add this


class EmployeeDetialView(APIView):
    def get(self, request, id):
        emp = Employee.objects.get(id=id)
        seri = EmployeeSerializer(emp)
        return Response(seri.data)

    def put(self, request, id):
        try:
            emp = Employee.objects.get(id=id)
            seri = EmployeeSerializer(emp, data=request.data)
            if seri.is_valid():
                seri.save()
                return Response(seri.data)
            return Response(seri.errors, status=400)  # Return validation errors
        except Employee.DoesNotExist:
            return Response({"error": "Employee not found"}, status=404)


class StudentView(APIView):
    def get(self, request):
        sutdent = Student.objects.get()
        seri_student = StudentSerializer(sutdent)
        return Response(seri_student.data)


class AccountUserView(APIView):
    def get(self, request):
        account = AccountUsers.objects.all()
        seri_account = AccountUserSerializer(account, many=True)
        return Response(seri_account.data)


# Generic View and Mixins


class AccountGenericView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = AccountUsers.objects.all()
    serializer_class = AccountUserSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class EmployeeeGenericView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(self.request)


class EmployeeeDetailGenericView(
    GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin
):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk=pk)

    def put(self, request, pk):
        return self.update(request, pk=pk)

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
