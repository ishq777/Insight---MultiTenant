from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from core.models import BaseModel

# -------- MANAGER --------
class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("User must have email")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_admin", True)

        return self.create_user(email, password, **extra_fields)


# -------- USER --------
class User(AbstractBaseUser,BaseModel, PermissionsMixin):
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    # roles
    is_admin = models.BooleanField(default=False)
    is_tenant = models.BooleanField(default=False)

    # django required
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    # audit
    created_by = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_users"
    )


    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def save(self, *args, **kwargs):
        if self.is_admin and self.is_tenant:
            raise ValueError("User cannot be both admin and tenant")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email