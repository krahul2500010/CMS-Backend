from django.db import models
import uuid

class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class TenantManager(models.Manager):
    def get_queryset(self):
        from .middleware import get_current_organization
        queryset = super().get_queryset()
        org = get_current_organization()
        if org:
            return queryset.filter(organization=org)
        return queryset

class TenantModel(BaseModel):
    organization = models.ForeignKey('users.Organization', on_delete=models.CASCADE, related_name="%(class)s_related", null=True, blank=True)
    
    objects = TenantManager()
    admin_objects = models.Manager()

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        from .middleware import get_current_organization
        if not self.organization:
            self.organization = get_current_organization()
        super().save(*args, **kwargs)
