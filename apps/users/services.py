class RBACService:
    @staticmethod
    def has_permission(user, permission_codename):
        """
        Check if user has a specific permission codename within their organization.
        """
        if user.is_superuser:
            return True
            
        if not user.organization:
            return False
            
        return user.org_roles.filter(permissions__codenon=permission_codename).exists()

    @staticmethod
    def get_user_permissions(user):
        if user.is_superuser:
            return ["*"]
        return list(user.org_roles.values_list('permissions__codenon', flat=True).distinct())
