from django.shortcuts import render
from django.db.models import Avg, Count
from spotify_app.models import Genre, Track
from django.shortcuts import render, redirect, get_object_or_404
from .models import Track, TrackArtist
from .forms import TrackForm

def track_update(request, pk):
    track = get_object_or_404(Track, pk=pk)

    if request.method == "POST":
        form = TrackForm(request.POST, instance=track)
        if form.is_valid():
            track = form.save()
            TrackArtist.objects.filter(track=track).delete()
            for artist in form.cleaned_data['artists']:
                TrackArtist.objects.create(track=track, artist=artist)
            return redirect('index')
    else:
        initial = {
            'artists': track.track_artists.values_list('artist', flat=True)
        }
        form = TrackForm(instance=track, initial=initial)

    return render(request, 'spotify_app/track_form.html', {
        'form': form,
        'title': 'Редактирование трека'
    })
def track_delete(request, pk):
    track = get_object_or_404(Track, pk=pk)

    if request.method == "POST":
        track.delete()
        return redirect('index')

    return render(request, 'spotify_app/track_confirm_delete.html', {
        'track': track
    })

def track_create(request):
    if request.method == "POST":
        form = TrackForm(request.POST)
        if form.is_valid():
            track = form.save()
            artists = form.cleaned_data['artists']
            for artist in artists:
                TrackArtist.objects.create(track=track, artist=artist)
            return redirect('index')
    else:
        form = TrackForm()

    return render(request, 'spotify_app/track_form.html', {
        'form': form,
        'title': 'Добавление трека'
    })

def index(request):
    genre_stats = Genre.objects.annotate(
        track_count=Count('tracks'),
        avg_popularity=Avg('tracks__popularity'),
        avg_danceability=Avg('tracks__danceability'),
        avg_energy=Avg('tracks__energy'),
        avg_valence=Avg('tracks__valence'),
    ).filter(track_count__gt=10).order_by('-avg_popularity')[:30]

    tracks = Track.objects.select_related('genre').order_by('-popularity')[:50]

    context = {
        'genre_stats': genre_stats,
        'tracks': tracks,
        'total_tracks': Track.objects.count(),
    }
    return render(request, 'spotify_app/index.html', context)