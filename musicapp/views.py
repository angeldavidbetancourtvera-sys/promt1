from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy

from .forms import LoginForm, SongForm
from .models import PlaybackEvent, Song, build_playlist_for_user


@login_required
def home(request):
    return render(request, 'musicapp/home.html')


@login_required
def catalog(request):
    query = request.GET.get('q', '').strip()
    songs = Song.search(query)
    return render(request, 'musicapp/catalog.html', {'songs': songs, 'query': query})


@login_required
def play_song(request, song_id):
    song = get_object_or_404(Song, id=song_id)
    PlaybackEvent.objects.create(user=request.user, song=song)
    return redirect('catalog')


@login_required
def playlist(request):
    weekly = build_playlist_for_user(request.user, days=7)
    monthly = build_playlist_for_user(request.user, days=30)
    return render(request, 'musicapp/playlist.html', {'playlist': weekly, 'monthly_playlist': monthly})


@login_required
def create_song(request):
    if request.method == 'POST':
        form = SongForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalog')
    else:
        form = SongForm()
    return render(request, 'musicapp/song_form.html', {'form': form})


@login_required
def update_song(request, song_id):
    song = get_object_or_404(Song, id=song_id)
    if request.method == 'POST':
        form = SongForm(request.POST, instance=song)
        if form.is_valid():
            form.save()
            return redirect('catalog')
    else:
        form = SongForm(instance=song)
    return render(request, 'musicapp/song_form.html', {'form': form})


@login_required
def delete_song(request, song_id):
    song = get_object_or_404(Song, id=song_id)
    song.delete()
    return redirect('catalog')


class CustomLoginView(LoginView):
    form_class = LoginForm
    template_name = 'registration/login.html'
    next_page = reverse_lazy('home')


def custom_logout(request):
    logout(request)
    return redirect('login')
