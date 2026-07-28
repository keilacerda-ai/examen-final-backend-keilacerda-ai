from django.db import models

class Artist(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    genre = models.CharField(max_length=100)
    picture = models.ImageField(upload_to="artists/")

    def __str__(self):
        return self.name


class Album(models.Model):
    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name="albums"
    )

    title = models.CharField(max_length=150)
    release_year = models.PositiveIntegerField()
    description = models.TextField()

    def __str__(self):
        return self.title