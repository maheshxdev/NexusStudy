# accounts/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, LoginForm, ProfileEditForm
from .models import CustomUser

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/register.html', context)

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                form.add_error(None, "Invalid username or password.")
    else:
        form = LoginForm()
        
    context = {'form': form}
    return render(request, 'accounts/login.html', context)

@login_required
def profile_view(request, username):
    profile_user = get_object_or_404(CustomUser, username=username)
    context = {
        'profile_user': profile_user
    }
    return render(request, 'accounts/profile.html', context)

# --- THIS IS THE UPDATED VIEW ---
@login_required
def profile_edit_view(request):
    """Handles the form for editing the currently logged-in user's profile."""
    print(request)
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=request.user)
    context = {'form': form}
    return render(request, 'accounts/profileEdit.html', context)