# video_call/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Room
from .forms import RoomCreationForm

def home_view(request):
    return render(request, 'video_call/home.html')

# video_call/views.py

@login_required
def rooms_view(request):
    """Renders the page that lists all available study rooms from the database."""
    query = request.GET.get('q')
    now = timezone.now() # Get the current time
    
    # Get all rooms, ordered by their start time
    rooms = Room.objects.all().order_by('-start_time')
    
    if query:
        rooms = rooms.filter(name__icontains=query)
    
    # Pass both the rooms and the current time to the template
    context = {
        'rooms': rooms,
        'now': now,
    }
    return render(request, 'video_call/rooms.html', context)

def about_view(request):
    return render(request, 'video_call/about.html')

@login_required
def create_room_view(request):
    if request.method == 'POST':
        form = RoomCreationForm(request.POST)
        if form.is_valid():
            room = form.save(commit=False)
            room.organizer = request.user
            room.save()
            return redirect('rooms')
    else:
        form = RoomCreationForm()
    
    context = {'form': form}
    return render(request, 'video_call/create_room.html', context)

@login_required
def room_view(request, room_name):
    room = get_object_or_404(Room, slug=room_name)
    context = {'room': room}
    now = timezone.now()

    # Time-based authorization
    if now < room.start_time:
        context['access_denied_reason'] = 'too_early'
        return render(request, 'video_call/room_access_denied.html', context)
    if now >= room.end_time:
        context['access_denied_reason'] = 'session_over'
        return render(request, 'video_call/room_access_denied.html', context)

    time_remaining = (room.end_time - now)
    context['time_remaining'] = time_remaining

    # Password-based authorization
    context['is_authorized'] = False
    if not room.is_private:
        context['is_authorized'] = True
    elif request.session.get(f'authorized_room_{room.id}', False):
        context['is_authorized'] = True

    if request.method == 'POST' and room.is_private:
        password = request.POST.get('password')
        if room.check_password(password):
            request.session[f'authorized_room_{room.id}'] = True
            context['is_authorized'] = True
        else:
            context['error'] = 'Incorrect password.'
    
    return render(request, 'video_call/room.html', context)