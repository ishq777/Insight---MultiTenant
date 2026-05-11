from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


# ------------------ LOGIN ------------------
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid credentials")

        if not user.check_password(password):
            raise serializers.ValidationError("Invalid credentials")

        if not user.is_active:
            raise serializers.ValidationError("User inactive")

        attrs["user"] = user
        return attrs

    def to_representation(self, instance):
        user = instance["user"]
        refresh = RefreshToken.for_user(user)

        role = "admin" if user.is_admin else "tenant"

        return {
            "tokens": {
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            },
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name,
                "role": role,
                "created_by": user.created_by.id if user.created_by else None
            }
        }


# ------------------ CREATE ADMIN ------------------
class AdminCreateSerializer(serializers.ModelSerializer):
    #created_by = serializers.CharField()
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "email", "name", "password"]
       


    def create(self, validated_data):
        request = self.context.get("request")
        password = validated_data.pop("password")

        user = User.objects.create(
            is_admin=True,
            is_staff=True,
            #created_by=request.user,
            **validated_data
        )
        user.set_password(password)
        user.save()
        return user


# ------------------ USER RESPONSE ------------------
class UserSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
    created_by = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "email", "name", "role", "created_by"]

    def get_role(self, obj):
        if obj.is_admin:
            return "admin"
        elif obj.is_tenant:
            return "tenant"
        return "user"

    def get_created_by(self, obj):
        return obj.created_by.id if obj.created_by else None