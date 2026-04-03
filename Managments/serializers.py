from rest_framework import serializers
from .models import ManagmentUserDetails, ManagmentUsers


class ManagmentUserDetailsSerializers(serializers.ModelSerializer):
    class Meta:
        model = ManagmentUserDetails
        fields = "__all__"
        extra_kwargs = {"managment_users": {"required": False}}


class ManagmentUserSerializers(serializers.ModelSerializer):
    managment_user_details = ManagmentUserDetailsSerializers()

    class Meta:
        model = ManagmentUsers
        fields = "__all__"

    def create(self, validated_data):
        managment_user_details = validated_data.pop("managment_user_details", None)
        user = ManagmentUsers.objects.create(**validated_data)
        if managment_user_details:
            ManagmentUserDetails.objects.create(
                managment_users=user, **managment_user_details
            )

        return user

    def update(self, instance, validated_data):
        managment_user_details = validated_data.pop("managment_user_details", None)
        instance.name = validated_data.get("name", instance.name)
        instance.phone_number = validated_data.get(
            "phone_number", instance.phone_number
        )
        instance.post = validated_data.get("post", instance.post)
        instance.save()

        if managment_user_details:
            details = instance.managment_user_details
            details.address = managment_user_details.get("address", details.address)
            details.gender = managment_user_details.get("gender", details.gender)
        return instance
