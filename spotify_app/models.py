from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Жанр")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"
        ordering = ['name']


class Artist(models.Model):
    name = models.CharField(max_length=300, unique=True, verbose_name="Исполнитель")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Исполнитель"
        verbose_name_plural = "Исполнители"
        ordering = ['name']


class Track(models.Model):
    track_id = models.CharField(max_length=22, primary_key=True, verbose_name="Spotify ID")
    title = models.CharField(max_length=300, verbose_name="Название трека")
    album_name = models.CharField(max_length=300, blank=True, verbose_name="Альбом")
    popularity = models.IntegerField(verbose_name="Популярность (0–100)")
    duration_ms = models.IntegerField(verbose_name="Длительность (мс)")
    explicit = models.BooleanField(verbose_name="Explicit")

    danceability = models.FloatField(verbose_name="Танцевальность")
    energy = models.FloatField(verbose_name="Энергия")
    key = models.IntegerField(verbose_name="Тональность (0–11)")
    loudness = models.FloatField(verbose_name="Громкость (dB)")
    mode = models.IntegerField(verbose_name="Лад (0=minor, 1=major)")
    speechiness = models.FloatField(verbose_name="Речевой характер")
    acousticness = models.FloatField(verbose_name="Акустичность")
    instrumentalness = models.FloatField(verbose_name="Инструментальность")
    liveness = models.FloatField(verbose_name="Живость")
    valence = models.FloatField(verbose_name="Позитивность")
    tempo = models.FloatField(verbose_name="Темп (BPM)")
    time_signature = models.IntegerField(verbose_name="Размерность такта")

    genre = models.ForeignKey(
        Genre,
        on_delete=models.PROTECT,
        related_name='tracks',
        verbose_name="Жанр"
    )

    def __str__(self):
        genre_name = self.genre.name if self.genre else "Без жанра"
        return f"{self.title} – {genre_name}"

    class Meta:
        verbose_name = "Трек"
        verbose_name_plural = "Треки"
        ordering = ['-popularity']


class TrackArtist(models.Model):
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name='track_artists')
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='track_artists')
    is_primary = models.BooleanField(default=False)

    class Meta:
        unique_together = [['track', 'artist']]
        verbose_name = "Связь трек-артист"
        verbose_name_plural = "Связи трек-артист"