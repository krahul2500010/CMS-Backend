from django.contrib.auth.models import AbstractUser
from django.db import models
from common.models import BaseModel

class Organization(BaseModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class PermissionSet(BaseModel):
    name = models.CharField(max_length=100)
    codenon = models.CharField(max_length=100, unique=True, help_text="e.g., customers.view_all")
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class OrganizationRole(BaseModel):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='org_roles')
    name = models.CharField(max_length=100)
    permissions = models.ManyToManyField(PermissionSet, blank=True)

    class Meta:
        unique_together = ('organization', 'name')

    def __str__(self):
        return f"{self.name} @ {self.organization.name}"

class User(AbstractUser, BaseModel):
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True, related_name='users')
    org_roles = models.ManyToManyField(OrganizationRole, related_name='users', blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    bio = models.TextField(blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

    @property
    def is_admin(self):
        return self.roles.filter(name='ADMIN').exists() or self.is_superuser
