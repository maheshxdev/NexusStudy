# accounts/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User # Import the default User model
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    
    # This controls what you see in the list of users in the admin
    list_display = ['email', 'username', 'display_name', 'is_staff']
    
    # This controls the layout of the user *editing* page in the admin
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Profile Fields', {'fields': ('display_name', 'bio')}),
    )
    # This controls the layout of the user *creation* page in the admin
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('display_name', 'email')}),
    )

# First, we unregister the old, built-in User admin.
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

# Then, we register our new CustomUser admin.
admin.site.register(CustomUser, CustomUserAdmin)