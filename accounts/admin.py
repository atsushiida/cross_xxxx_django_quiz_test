from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # 表示に使うフィールドを変更
    list_display = ('account_id', 'email', 'first_name', 'last_name', 'is_staff', 'is_active')
    ordering = ('account_id',)

    # フィールド構成を調整
    fieldsets = (
        (None, {'fields': ('account_id', 'email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'birth_date')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'created_at', 'updated_at')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('account_id', 'email', 'password1', 'password2', 'is_active', 'is_staff', 'is_superuser'),
        }),
    )
    
admin.site.unregister(Group)  # Groupモデルは不要のため非表示にします