import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from bookstore.models import Author, Book
from datetime import date

# Purana data saaf karo taake double na ho
Book.objects.all().delete()
Author.objects.all().delete()

# Authors banao
a1 = Author.objects.create(name='J.K. Rowling', birth_date=date(1965, 7, 31), country='UK')
a2 = Author.objects.create(name='George Orwell', birth_date=date(1903, 6, 25), country='UK')
a3 = Author.objects.create(name='Allama Iqbal', birth_date=date(1877, 11, 9), country='Pakistan')

# Books banao
Book.objects.create(title='Harry Potter', author=a1, published_date=date(1997, 6, 26), isbn='9780747532699')
Book.objects.create(title='Harry Potter and the Chamber of Secrets', author=a1, published_date=date(1998, 7, 2), isbn='9780747538493')
Book.objects.create(title='1984', author=a2, published_date=date(1949, 6, 8), isbn='9780451524935')
Book.objects.create(title='Animal Farm', author=a2, published_date=date(1945, 8, 17), isbn='9780451526342')
Book.objects.create(title='Bang-e-Dara', author=a3, published_date=date(1924, 1, 1), isbn='9789693500012')

print("Data Successfully Added!")
print(f"Authors: {Author.objects.count()}, Books: {Book.objects.count()}")