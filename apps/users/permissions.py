from rest_framework import permissions
from .services import RBACService

class HasPermission(permissions.BasePermission):
    """
    Custom permission to check for specific RBAC permission codenames.
    """
    def __init__(self, permission_codename):
        self.permission_codename = permission_codename

    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        return RBACService.has_permission(request.user, self.permission_codename)

class IsOrgAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        return request.user.is_superuser or request.user.org_roles.filter(name='ADMIN').exists()

class IsReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS
