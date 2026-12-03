from django.http import HttpResponse

def blog_list(request):
    return HttpResponse("Displaying list of all blog posts")

def blog_by_year(request, year):
    return HttpResponse(f"Displaying blog posts published in year: {year}")

def blog_by_year_month(request, year, month):
    return HttpResponse(f"Displaying blog posts published in year: {year} and month: {month}")

def blog_detail(request, slug):
    return HttpResponse(f"Displaying details of blog post with slug: {slug}")