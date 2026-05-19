from django.db import models
from django.contrib.auth.models import User


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Movie(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 11)]

    title = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(upload_to='movies/', blank=True, null=True)
    release_year = models.PositiveIntegerField()
    director = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    duration = models.PositiveIntegerField()
    language = models.CharField(max_length=100, default='Русский')
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    genres = models.ManyToManyField(Genre, related_name='movies')

    def __str__(self):
        return f'{self.title}---{self.release_year}'
    

class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.author.username}---{self.movie.title}'


class VIPSeat(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vip_seat')
    seat_number = models.PositiveIntegerField(unique=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='vip_seats')
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'VIP #{self.seat_number}---{self.user.username}'