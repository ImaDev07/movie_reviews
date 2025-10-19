from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=255, verbose_name='Название фильма')
    description = models.TextField(blank=True, null=True, verbose_name='Описание фильма')
    year = models.PositiveIntegerField(verbose_name='Год выпуска')

    def __str__(self):
        return f'{self.title} ({self.year})'


class Review(models.Model):
    movie = models.ForeignKey(Movie, related_name='reviews', on_delete=models.CASCADE, verbose_name='Фильм')
    author = models.CharField(max_length=255, verbose_name='Автор отзыва')
    text = models.TextField(verbose_name='Текст отзыва')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'Отзыв {self.author} к {self.movie.title}'
