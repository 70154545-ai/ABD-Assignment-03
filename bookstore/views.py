from django.http import HttpResponse

def book_detail(request, book_id):
    return HttpResponse(f"Displaying details of book with ID: {book_id}")

def author_books(request, author_name):
    return HttpResponse(f"Displaying books by author: {author_name}")

def genre_books(request, genre_slug):
    return HttpResponse(f"Displaying books in genre: {genre_slug}")

def search_books(request):
    query = request.GET.get('q', '')
    return HttpResponse(f"Searching for books with query: {query}")