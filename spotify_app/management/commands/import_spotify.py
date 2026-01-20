import csv
from pathlib import Path
from django.core.management.base import BaseCommand
from django.db import transaction
from spotify_app.models import Genre, Artist, Track, TrackArtist

class Command(BaseCommand):
    help = "Полный импорт треков из train.csv"

    def handle(self, *args, **options):
        MAX_ROWS = 10_000

        csv_path = Path(__file__).resolve().parent.parent.parent.parent / "train.csv"

        if not csv_path.exists():
            self.stdout.write(self.style.ERROR(f"CSV файл не найден: {csv_path}"))
            return

        # Очистка перед импортом
        self.stdout.write(self.style.WARNING("Очистка таблиц перед импортом..."))
        TrackArtist.objects.all().delete()
        Track.objects.all().delete()
        Artist.objects.all().delete()
        Genre.objects.all().delete()

        genres_cache = {}
        artists_cache = {}
        tracks = []
        track_artists = []

        row_count = 0
        skipped = 0

        with open(csv_path, encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                if row_count >= MAX_ROWS:
                    break

                row_count += 1
                try:
                    genre_name = row.get("track_genre", "").strip()
                    if not genre_name:
                        skipped += 1
                        continue

                    genre, _ = Genre.objects.get_or_create(name=genre_name)
                    genres_cache[genre_name] = genre

                    track = Track(
                        track_id=row["track_id"],
                        title=row.get("track_name", "Unknown Title"),
                        album_name=row.get("album_name", ""),
                        popularity=int(row.get("popularity", 0)),
                        duration_ms=int(row.get("duration_ms", 0)),
                        explicit=row.get("explicit", "false").lower() in ("true", "yes", "1", "t"),
                        danceability=float(row.get("danceability", 0.0)),
                        energy=float(row.get("energy", 0.0)),
                        key=int(row.get("key", 0)),
                        loudness=float(row.get("loudness", 0.0)),
                        mode=int(row.get("mode", 0)),
                        speechiness=float(row.get("speechiness", 0.0)),
                        acousticness=float(row.get("acousticness", 0.0)),
                        instrumentalness=float(row.get("instrumentalness", 0.0)),
                        liveness=float(row.get("liveness", 0.0)),
                        valence=float(row.get("valence", 0.0)),
                        tempo=float(row.get("tempo", 0.0)),
                        time_signature=int(row.get("time_signature", 4)),
                        genre=genre,
                    )
                    tracks.append(track)

                    artists_str = row.get("artists", "").strip()
                    if artists_str and artists_str != "[]":
                        artist_names = [
                            n.strip().strip('"[]')
                            for n in artists_str.split(";")
                            if n.strip()
                        ]
                        for artist_name in artist_names:
                            artist, _ = Artist.objects.get_or_create(name=artist_name)
                            artists_cache[artist_name] = artist
                            track_artists.append((track, artist))

                    if row_count % 1000 == 0:
                        self.stdout.write(f"Обработано {row_count:,} строк")

                except Exception as e:
                    self.stdout.write(self.style.WARNING(
                        f"Строка {row_count}: {e} → пропущена"
                    ))
                    skipped += 1

        # Сохранение
        with transaction.atomic():
            Track.objects.bulk_create(tracks, ignore_conflicts=True)
            TrackArtist.objects.bulk_create(
                [TrackArtist(track=t, artist=a, is_primary=False) for t, a in track_artists],
                ignore_conflicts=True
            )

        self.stdout.write(self.style.SUCCESS(
            f"Импорт завершён!\n"
            f"Обработано строк: {row_count:,}\n"
            f"Добавлено треков: {Track.objects.count():,}\n"
            f"Добавлено артистов: {Artist.objects.count():,}\n"
            f"Добавлено жанров: {Genre.objects.count():,}\n"
            f"Добавлено связей: {TrackArtist.objects.count():,}\n"
            f"Пропущено строк: {skipped:,}"
        ))