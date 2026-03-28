from django.contrib import admin
from .models import User, OrganizationRole, PermissionSet, Organization

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'username', 'organization', 'is_staff')
    list_filter = ('organization', 'is_staff')

@admin.register(OrganizationRole)
class OrganizationRoleAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization')

@admin.register(PermissionSet)
class PermissionSetAdmin(admin.ModelAdmin):
    list_display = ('name', 'codenon')
