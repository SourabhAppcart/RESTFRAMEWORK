from django.contrib import admin
from .models import Employee, EmployeeDetails, Student, StudentDetails, AccountUsers


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "position")
    search_fields = ("name", "email", "position")
    list_filter = ("position",)


@admin.register(EmployeeDetails)
class EmployeeDetailsAdmin(admin.ModelAdmin):
    list_display = ("id", "employee", "phone_number", "gender")
    search_fields = ("employee__name", "phone_number")
    list_filter = ("gender",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "roll_no")
    search_fields = ("name", "email", "roll_no")


@admin.register(StudentDetails)
class StudentDetailsAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "address", "mobile_number", "date_of_birth")
    search_fields = ("student", "address", "mobile_number", "date_of_birth")


@admin.register(AccountUsers)
class AccountUsersAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone_number", "age")
    search_fields = ("name",)
