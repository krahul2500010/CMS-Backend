from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import User, OrganizationRole, Organization, PermissionSet

User = get_user_model()

class PermissionSetSerializer(serializers.ModelSerializer):
    class Meta:
        model = PermissionSet
        fields = '__all__'

class OrganizationRoleSerializer(serializers.ModelSerializer):
    permissions = PermissionSetSerializer(many=True, read_only=True)
    
    class Meta:
        model = OrganizationRole
        fields = '__all__'

class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    org_roles = OrganizationRoleSerializer(many=True, read_only=True)
    
    class Meta:
        model = User
        fields = ('id', 'email', 'username', 'organization', 'org_roles', 'is_staff')

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'username', 'password', 'organization')

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
