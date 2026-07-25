from rest_framework.permissions import SAFE_METHODS
from rest_framework.permissions import BasePermission


class RolePermission(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        if request.method == "POST":
            return request.user.role == "journalist"

        if request.method in ["PUT", "PATCH"]:
            return request.user.role in [
                "journalist",
                "editor",
            ]

        if request.method == "DELETE":
            return request.user.role == "editor"

        return False
