from rest_framework.permissions import BasePermission, SAFE_METHODS
def user_role(user):
    if not user.is_authenticated: return None
    if user.is_staff or user.is_superuser: return "admin"
    return getattr(getattr(user, "profile", None), "role", None)

class IsProviderOrVolunteer(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and user_role(request.user) in ["provider","volunteer","admin"]
