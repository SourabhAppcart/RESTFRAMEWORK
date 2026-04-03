from rest_framework import serializers
from .models import Employee, EmployeeDetails, Student, StudentDetails, AccountUsers


class EmployeeDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeDetails
        fields = "__all__"
        extra_kwargs = {"employee": {"read_only": True}}


class EmployeeSerializer(serializers.ModelSerializer):
    emp_details = EmployeeDetailsSerializer(source="details")

    class Meta:
        model = Employee
        fields = "__all__"

    def create(self, validate_data):
        details_data = validate_data.pop("details")
        employee = Employee.objects.create(**validate_data)
        EmployeeDetails.objects.create(employee=employee, **details_data)
        return employee

    def update(self, instance, validated_data):
        detail_data = validated_data.pop("details", None)

        instance.name = validated_data.get("name", instance.name)
        instance.email = validated_data.get("email", instance.email)
        instance.position = validated_data.get("position", instance.position)
        instance.save()

        if detail_data:
            detail = instance.details
            detail.address = detail_data.get("address", detail.address)
            detail.phone_number = detail_data.get("phone_number", detail.phone_number)
            detail.gender = detail_data.get("gender", detail.gender)
            detail.save()

        return instance


class StudentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentDetails
        fields = "__all__"


class StudentSerializer(serializers.ModelSerializer):
    student_details = StudentDetailSerializer()

    # phone_num = serializers.CharField(
    #     source="student_details.mobile_number", read_only=True
    # )

    class Meta:
        model = Student
        fields = "__all__"

    def create(self, validated_data):
        details_data = validated_data.pop("student_details")
        student = Student.objects.create(**validated_data)
        StudentDetails.objects.create(student=student, **details_data)
        return student

    def update(self, instance, validated_data):
        details_data = validated_data.pop("student_details", None)

        instance.name = validated_data.get("name", instance.name)
        instance.email = validated_data.get("email", instance.email)
        instance.roll_no = validated_data.get("roll_no", instance.roll_no)
        instance.save()

        if details_data:
            detail = instance.student_details
            detail.address = details_data.get("address", detail.address)
            detail.mobile_number = details_data.get(
                "mobile_number", detail.mobile_number
            )
            detail.date_of_birth = details_data.get(
                "date_of_birth", detail.date_of_birth
            )
            detail.save()
        return instance


class AccountUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountUsers
        fields = "__all__"
