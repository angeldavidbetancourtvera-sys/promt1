from collections import Counter

from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone


class Song(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    duration = models.CharField(max_length=10)
    description = models.TextField(blank=True)
    cover_url = models.URLField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f'{self.title} - {self.artist}'

    @classmethod
    def search(cls, query):
        if not query:
            return cls.objects.all()
        q = query.strip()
        return cls.objects.filter(models.Q(title__icontains=q) | models.Q(artist__icontains=q))


class PlaybackEvent(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='playback_events')
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name='playback_events')
    played_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-played_at']


class PlaylistSnapshot(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='playlist_snapshots')
    period = models.CharField(max_length=20)
    created_at = models.DateTimeField(default=timezone.now)
    songs = models.ManyToManyField(Song, related_name='playlist_snapshots')


def build_playlist_for_user(user, days=7):
    since = timezone.now() - timezone.timedelta(days=days)
    events = PlaybackEvent.objects.filter(user=user, played_at__gte=since)
    counts = Counter(event.song_id for event in events)
    songs = Song.objects.filter(id__in=counts.keys())
    items = []
    for song in songs:
        items.append({'song': song, 'plays': counts[song.id]})
    items.sort(key=lambda item: item['plays'], reverse=True)
    return items
