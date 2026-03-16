# video_call/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('rooms/', views.rooms_view, name='rooms'),
    path('room/<str:room_name>/', views.room_view, name='room'),
    path('about/', views.about_view, name='about'),
    path('create-room/', views.create_room_view, name='create-room'),
]