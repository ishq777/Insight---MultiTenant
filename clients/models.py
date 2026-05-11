from django.db import models
from django_tenants.models import TenantMixin, DomainMixin
from core.models import BaseModel
from admin_apps.industry.models import Industry
from django.contrib.auth import get_user_model
from django.utils.text import slugify

User = get_user_model()


class Client(TenantMixin, BaseModel):
   

    company_name = models.CharField(max_length=100)
    company_reg_num = models.CharField(max_length=30)
    location = models.CharField(max_length=50)

    industry = models.ForeignKey(Industry, on_delete=models.CASCADE, related_name='clients')

    organization_admin = models.CharField(max_length=40)

    admin_email = models.EmailField()

    employee_base = models.IntegerField()

    client_logo = models.FileField(upload_to='logos/', null=True, blank=True)

    onboarding_date = models.DateField()
    ending_date = models.DateField()

    status = models.BooleanField(default=True)

    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True)


    # default true, schema will be automatically created and synced when it is saved
    auto_create_schema = True

    def save(self, *args, **kwargs):

        if not self.schema_name:

            self.schema_name = slugify(
                self.company_name
            ).replace("-", "_")

        super().save(*args, **kwargs)

        
    def __str__(self):
        return self.company_name
    

class Domain(DomainMixin):
    pass





class ClientUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="client_profile")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="users")

    def __str__(self):
        return f"{self.user} -> {self.client}"