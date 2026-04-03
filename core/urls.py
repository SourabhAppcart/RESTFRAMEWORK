from django.urls import path
from . import views

urlpatterns = [
    path("test/", views.test_api, name="test_api"),
    path("employees/", views.employee_list, name="employee_list"),
    path("employees-save/", views.create_employee, name="employee_save"),
    path(
        "employees-classapi/",
        views.EmployeeAPIVIEW.as_view(),
        name="employees-classapi",
    ),
    path(
        "employees-classapi/<int:id>/",
        views.EmployeeDetialView.as_view(),
        name="employees-classapi",
    ),
    path(
        "student-classapi/",
        views.StudentView.as_view(),
        name="student-classapi",
    ),
    path(
        "account-classapi/",
        views.AccountUserView.as_view(),
        name="student-classapi",
    ),
    path(
        "accounts-genericapi/",
        views.AccountGenericView.as_view(),
        name="student-classapi",
    ),
    path(
        "employee-genericapi/",
        views.EmployeeeGenericView.as_view(),
        name="student-classapi",
    ),
    path("employee-genericapi/<int:pk>/", views.EmployeeeDetailGenericView.as_view()),
]
