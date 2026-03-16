# video_call/forms.py

from django import forms
from django.utils import timezone
from .models import Room

class RoomCreationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=False, help_text="Only required if the room is private.")
    
    class Meta:
        model = Room
        fields = ['name', 'start_time', 'end_time', 'description', 'is_private', 'password']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'start_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'is_private': forms.CheckboxInput(),
        }

    def clean_start_time(self):
        start_time = self.cleaned_data.get('start_time')
        if start_time and start_time < timezone.now():
            raise forms.ValidationError("You cannot schedule a session in the past.")
        return start_time

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        if start_time and end_time and end_time <= start_time:
            self.add_error('end_time', "End time must be after the start time.")
        
        is_private = cleaned_data.get("is_private")
        password = cleaned_data.get("password")
        if is_private and not password:
            self.add_error('password', "A password is required for private rooms.")
        return cleaned_data

    def save(self, commit=True):
        room = super().save(commit=False)
        password = self.cleaned_data.get("password")
        if room.is_private and password:
            room.set_password(password)
        else:
            room.password = None
        if commit:
            room.save()
        return room