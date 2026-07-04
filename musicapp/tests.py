from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from .models import PlaybackEvent, Song, build_playlist_for_user


class MusicAppTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='tester', password='secret123')
        self.song_one = Song.objects.create(title='Ocean Breeze', artist='Luna', genre='Indie', duration='03:20')
        self.song_two = Song.objects.create(title='Midnight Echo', artist='Nova', genre='Pop', duration='02:50')

    def test_home_requires_login(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_logout_redirects_to_login(self):
        self.client.force_login(self.user)
        response = self.client.get('/logout/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_search_finds_song_by_title_or_artist(self):
        results = Song.search('luna')
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first(), self.song_one)

    def test_weekly_and_monthly_playlists_are_built_from_recent_events(self):
        PlaybackEvent.objects.create(user=self.user, song=self.song_one, played_at=timezone.now() - timedelta(days=2))
        PlaybackEvent.objects.create(user=self.user, song=self.song_one, played_at=timezone.now() - timedelta(days=4))
        PlaybackEvent.objects.create(user=self.user, song=self.song_two, played_at=timezone.now() - timedelta(days=10))

        weekly = build_playlist_for_user(self.user, days=7)
        monthly = build_playlist_for_user(self.user, days=30)

        self.assertEqual(len(weekly), 1)
        self.assertEqual(weekly[0]['song'], self.song_one)
        self.assertEqual(weekly[0]['plays'], 2)
        self.assertEqual(len(monthly), 2)
        self.assertEqual([item['song'].title for item in monthly], ['Ocean Breeze', 'Midnight Echo'])
