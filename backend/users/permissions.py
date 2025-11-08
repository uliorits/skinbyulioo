# permissions.py
from rest_framework.permissions import BasePermission

# Admin-only permission
class IsAdminUser(BasePermission):
    """
    Allows access only to admin users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_staff)

# Owner-only permission
class IsOwner(BasePermission):
    """
    Allows access only to the object's owner (used for update/delete profile)
    """
    def has_object_permission(self, request, view, obj):
        return obj == request.user
