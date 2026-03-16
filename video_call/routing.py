# video_call/routing.py

from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    # Route for the video call signaling
    re_path(r'ws/video-call/(?P<room_name>[\w-]+)/$', consumers.VideoCallConsumer.as_asgi()),

    # Route for the chat
    re_path(r'ws/chat/(?P<room_name>[\w-]+)/$', consumers.ChatConsumer.as_asgi()),
]