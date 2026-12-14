from django.contrib import admin

from ..admin import CustomFieldAdmin, CustomFieldValueAdminMixin
from ..models import CustomField
from .models import ModelA, ModelB, SomeModel

site = admin.AdminSite(name="cf_admin")


@admin.register(SomeModel, site=site)
@admin.register(SomeModel)
class SomeModelAdmin(CustomFieldValueAdminMixin, admin.ModelAdmin):
    pass


@admin.register(ModelA, site=site)
@admin.register(ModelA)
class ModelAAdmin(CustomFieldValueAdminMixin, admin.ModelAdmin):
    pass


@admin.register(ModelB, site=site)
@admin.register(ModelB)
class ModelBAdmin(CustomFieldValueAdminMixin, admin.ModelAdmin):
    pass


site.register(CustomField, CustomFieldAdmin)
