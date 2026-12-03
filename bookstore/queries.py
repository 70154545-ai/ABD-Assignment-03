import os
import django
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from bookstore.models import Author, Book
from django.db.models import Count

print("===== Q1 (a) - List of All Books =====")
for book in Book.objects.all():
    print(f"ID: {book.id} | Title: {book.title} | Author: {book.author.name} | Date: {book.published_date} | ISBN: {book.isbn}")

print("\n===== Q1 (b) - Details of Book with ID = 1 =====")
try:
    book = Book.objects.get(pk=1)
    print(f"Title: {book.title}")
    print(f"Author: {book.author.name}")
    print(f"Published Date: {book.published_date}")
    print(f"ISBN: {book.isbn}")
except Book.DoesNotExist:
    print("Book not found!")

print("\n===== Q2 (a) - Author Details + His Books =====")
author = Author.objects.get(name='J.K. Rowling')
print(f"Name: {author.name} | Birth Date: {author.birth_date} | Country: {author.country}")
print("Books written:")
for b in author.books.all():
    print(f" - {b.title} ({b.published_date})")

print("\n===== Q2 (b) - Authors + Number of Books =====")
for a in Author.objects.annotate(total_books=Count('books')):
    print(f"Author: {a.name} | Total Books: {a.total_books}")