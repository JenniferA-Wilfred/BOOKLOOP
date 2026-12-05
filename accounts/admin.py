from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.admin.sites import NotRegistered

from .models import Profile


# Unregister Django's default User admin
try:
    admin.site.unregister(User)
except NotRegistered:
    pass


# Register customized User admin
@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
    )

    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
    )


# Register Profile admin
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = ("user", "get_email", "avatar")

    search_fields = (
        "user__username",
        "user__email",
    )

    def get_email(self, obj):
        return obj.user.email

    get_email.short_description = "Email"
