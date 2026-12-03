from django.urls import path
from . import views

urlpatterns = [
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('author/<str:author_name>/', views.author_books, name='author_books'),
    path('genre/<slug:genre_slug>/', views.genre_books, name='genre_books'),
    path('search/', views.search_books, name='search_books'),
]