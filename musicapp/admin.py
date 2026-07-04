from django.contrib import admin

from .models import PlaybackEvent, PlaylistSnapshot, Song

admin.site.register(Song)
admin.site.register(PlaybackEvent)
admin.site.register(PlaylistSnapshot)
