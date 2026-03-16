# video_call/consumers.py

import json
from channels.generic.websocket import AsyncWebsocketConsumer

# This will store room information for the video call
rooms = {}

class VideoCallConsumer(AsyncWebsocketConsumer):
    # --- Keep all the existing VideoCallConsumer code exactly as it is ---
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'video_call_{self.room_name}'
        self.user = self.scope['user']
        if self.room_name not in rooms:
            rooms[self.room_name] = set()
        existing_peers = list(rooms[self.room_name])
        await self.channel_layer.group_add(self.room_group_name,self.channel_name)
        await self.accept()
        await self.send(text_data=json.dumps({'type': 'connection_established','peer_id': self.channel_name,}))
        peer_data = []
        for peer_id in existing_peers:
            peer_data.append({'peer_id': peer_id})
        await self.send(text_data=json.dumps({'type': 'existing_peers','peers': peer_data}))
        rooms[self.room_name].add(self.channel_name)
        await self.channel_layer.group_send(self.room_group_name,{'type': 'new_peer','peer_id': self.channel_name,'username': self.user.username})
    async def disconnect(self, close_code):
        if self.room_name in rooms:
            rooms[self.room_name].discard(self.channel_name)
        await self.channel_layer.group_send(self.room_group_name, {'type': 'peer_left', 'peer_id': self.channel_name})
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)
    async def receive(self, text_data):
        data = json.loads(text_data)
        target_peer_id = data.get('peer_id')
        data['sender_id'] = self.channel_name
        data['sender_username'] = self.user.username
        if target_peer_id:
            await self.channel_layer.send(target_peer_id, {'type': 'webrtc_signal', 'message': data})
    async def new_peer(self, event):
        if self.channel_name != event['peer_id']:
            await self.send(text_data=json.dumps(event))
    async def peer_left(self, event):
        if self.channel_name != event['peer_id']:
            await self.send(text_data=json.dumps(event))
    async def webrtc_signal(self, event):
        await self.send(text_data=json.dumps(event['message']))

# --- This is the complete, correct ChatConsumer ---
class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'
        self.user = self.scope['user']

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from WebSocket
    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['message']
        username = self.user.username

        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username
            }
        )

    # Receive message from room group
    async def chat_message(self, event):
        message = event['message']
        username = event['username']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'type': 'chat_message', # Add type for clarity
            'message': message,
            'username': username
        }))