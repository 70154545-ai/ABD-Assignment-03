from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<int:year>/', views.blog_by_year, name='blog_by_year'),
    path('blog/<int:year>/<int:month>/', views.blog_by_year_month, name='blog_by_year_month'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
]