from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ('user_type','profile_picture','resume','skills')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
