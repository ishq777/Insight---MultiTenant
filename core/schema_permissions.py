from django.db import connection
from django_tenants.utils import get_public_schema_name
from rest_framework.permissions import BasePermission


class IsPublicSchemaRoute(BasePermission):
    def has_permission(self, request, view):
        return connection.schema_name == get_public_schema_name()


class IsTenantSchemaRoute(BasePermission):
    def has_permission(self, request, view):
        return connection.schema_name != get_public_schema_name()
