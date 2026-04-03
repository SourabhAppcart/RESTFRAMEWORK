from django.db import models
from django.utils.translation import gettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "employee"


class EmployeeDetails(models.Model):
    employee = models.OneToOneField(
        Employee, on_delete=models.CASCADE, related_name="details"
    )
    address = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    gender_option = [
        ("M", "Male"),
        ("F", "Female"),
    ]
    gender = models.CharField(max_length=1, choices=gender_option)

    def __str__(self):
        return f"{self.employee.name}'s Details"

    class Meta:
        db_table = "employee_details"


class Student(models.Model):
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    roll_no = models.CharField(max_length=255)


class StudentDetails(models.Model):
    student = models.OneToOneField(
        Student, on_delete=models.CASCADE, related_name="student_details"
    )
    address = models.CharField(max_length=255)
    mobile_number = PhoneNumberField(verbose_name=_("Mobile Number"))
    date_of_birth = models.DateField(blank=True, null=True)


class AccountUsers(models.Model):
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=255)
    age = models.CharField(max_length=255)
