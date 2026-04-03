from django.db import models


# Create your models here.
class ManagmentUsers(models.Model):
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=255)
    post = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "managment_users"


class ManagmentUserDetails(models.Model):
    managment_users = models.OneToOneField(
        ManagmentUsers, on_delete=models.CASCADE, related_name="managment_user_details"
    )
    address = models.CharField(max_length=255)
    gender_option = [("M", "male"), ("F", "Female")]
    gender = models.CharField(max_length=1, choices=gender_option)

    class Meta:
        db_table = "managment_users_details"
