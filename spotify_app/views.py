from django.shortcuts import render
from django.db.models import Avg, Count
from spotify_app.models import Genre, Track

def index(request):
    genre_stats = Genre.objects.annotate(
        track_count=Count('tracks'),
        avg_popularity=Avg('tracks__popularity'),
        avg_danceability=Avg('tracks__danceability'),
        avg_energy=Avg('tracks__energy'),
        avg_valence=Avg('tracks__valence'),
    ).filter(track_count__gt=10).order_by('-avg_popularity')[:30]

    context = {
        'genre_stats': genre_stats,
        'total_tracks': Track.objects.count(),
    }
    return render(request, 'spotify_app/index.html', context)