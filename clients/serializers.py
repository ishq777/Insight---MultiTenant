from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Client, ClientUser, Domain
import re

User = get_user_model()


# ======================
# VIEW SERIALIZER
# ======================
class ClientViewSerializer(serializers.ModelSerializer):

    subscription_tenure = serializers.SerializerMethodField()

    class Meta:
        model = Client
        fields = "__all__"

    def get_subscription_tenure(self, obj):

        if obj.onboarding_date and obj.ending_date:
            return (
                obj.ending_date - obj.onboarding_date
            ).days

        return None


# ======================
# CREATE SERIALIZER
# ======================
class ClientCreateSerializer(serializers.ModelSerializer):

    # tenant login user fields
    email = serializers.EmailField(write_only=True)
    name = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Client

        fields = [
            "company_name",
            "company_reg_num",
            "location",
            "industry",
            "organization_admin",
            "admin_email",
            "employee_base",
            "client_logo",
            "onboarding_date",
            "ending_date",
            "status",

            # user fields
            "email",
            "name",
            "password",
        ]

    # ======================
    # VALIDATIONS
    # ======================
    def validate_email(self, value):

        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists"
            )

        return value

    def validate(self, data):

        if data["ending_date"] <= data["onboarding_date"]:

            raise serializers.ValidationError(
                "Ending date must be after onboarding date"
            )

        return data

    # ======================
    # CREATE LOGIC
    # ======================
    def create(self, validated_data):

        # extract tenant user data
        email = validated_data.pop("email")
        name = validated_data.pop("name")
        password = validated_data.pop("password")

        # generate schema name
        schema_name = re.sub(
            r"[^a-z0-9_]",
            "",
            validated_data["company_name"].lower()
        )

        # create tenant/client
        client = Client.objects.create(
            schema_name=schema_name,
            created_by=self.context["request"].user,
            **validated_data
        )

        # create domain
        Domain.objects.create(
            domain=f"{schema_name}.localhost",
            tenant=client,
            is_primary=True
        )

        # create tenant login user
        user = User.objects.create_user(
            email=email,
            name=name,
            password=password,
            is_tenant=True
        )

        # link user ↔ tenant
        ClientUser.objects.create(
            user=user,
            client=client
        )

        return client