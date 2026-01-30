from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Project, Task

from .models import Report

class CustomUserAdmin(UserAdmin):
    model = User

    # Display fields in the list view
    list_display = ('username', 'email', 'role', 'department', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')

    # Fields shown in admin form
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('role', 'department'),
        }),
    )

    # Fields shown when creating a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {
            'fields': ('role', 'department'),
        }),
    )

    search_fields = ('username', 'email')
    ordering = ('username',)

    #  Restrict access in admin: Only superuser or ADMIN role can view/edit Users
    def has_module_permission(self, request):
        # Superusers always have full access
        if request.user.is_superuser:
            return True
        # Only users with ADMIN role can access the User module
        return request.user.is_authenticated and request.user.role == 'ADMIN'

    def has_view_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return request.user.is_authenticated and request.user.role == 'ADMIN'

    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True
        return request.user.is_authenticated and request.user.role == 'ADMIN'

    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return request.user.is_authenticated and request.user.role == 'ADMIN'

    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return request.user.is_authenticated and request.user.role == 'ADMIN'


# Register models
admin.site.register(User, CustomUserAdmin)
admin.site.register(Project)
admin.site.register(Task)

# Register Report model with basic admin
@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('report_type', 'generated_by', 'created_at')
    list_filter = ('report_type', 'created_at')