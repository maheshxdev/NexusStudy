# accounts/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ("username", "display_name", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})
        self.fields['display_name'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})
        self.fields['email'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})

# --- THIS CLASS WAS MISSING ---
class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': ' '}))
# --- END OF MISSING CLASS ---

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'display_name', 'email')
        
        
class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        # Add 'username' to the list of fields
        fields = ('username', 'display_name', 'bio', 'email')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'display_name': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }