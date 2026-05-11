from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.is_admin
        )


class IsTenant(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.is_tenant
        )


class IsPlatformAdmin(IsAdmin):
    pass


class IsTenantAdmin(IsTenant):
    pass
