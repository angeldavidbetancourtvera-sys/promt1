from django.contrib import admin
from django.urls import path

from musicapp.views import (
    CustomLoginView,
    catalog,
    create_song,
    custom_logout,
    delete_song,
    home,
    play_song,
    playlist,
    update_song,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('catalog/', catalog, name='catalog'),
    path('song/new/', create_song, name='create_song'),
    path('song/<int:song_id>/edit/', update_song, name='update_song'),
    path('song/<int:song_id>/delete/', delete_song, name='delete_song'),
    path('song/<int:song_id>/play/', play_song, name='play_song'),
    path('playlist/', playlist, name='playlist'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', custom_logout, name='logout'),
]
