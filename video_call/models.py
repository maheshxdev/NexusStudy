# video_call/models.py

from django.db import models
from django.utils.text import slugify
from django.contrib.auth.hashers import make_password, check_password
from accounts.models import CustomUser

class Room(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    organizer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='organized_rooms')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    description = models.TextField(blank=True, null=True)
    
    is_private = models.BooleanField(default=False)
    password = models.CharField(max_length=128, blank=True, null=True)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        if not self.password: return False
        return check_password(raw_password, self.password)

    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name