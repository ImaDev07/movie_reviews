from django.contrib import admin
from .models import Movie, Review

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'description')
    search_fields = ('title', 'year')
    list_filter = ('year',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('author', 'movie', 'created_at')
    search_fields = ('author', 'movie__title')
    list_filter = ('created_at',)
