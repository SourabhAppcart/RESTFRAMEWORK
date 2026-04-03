from django.contrib import admin
from .models import ManagmentUserDetails, ManagmentUsers

# Register your models here.


@admin.register(ManagmentUserDetails)
class ManagmentUserDetailsAdmin(admin.ModelAdmin):
    list_display = ("managment_users", "address", "gender")
    search_fields = (
        "managment_users__name",
        "address",
    )  # Use double underscore to search related field


@admin.register(ManagmentUsers)
class ManagmentUsersAdmin(admin.ModelAdmin):  # Changed class name
    list_display = ("name", "phone_number", "post")  # Changed to correct fields
    search_fields = ("name", "phone_number")
