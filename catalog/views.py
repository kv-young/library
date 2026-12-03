from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from catalog.models import LiteraryFormat, Book, Author
from django.views import generic


def index(request: HttpRequest) -> HttpResponse:
    num_literary_formats = LiteraryFormat.objects.count()
    num_books = Book.objects.count()
    num_authors = Author.objects.count()
    request.session["num_visits"] = request.session.get("num_visits", 0) + 1
    context = {
        "num_literary_formats": num_literary_formats,
        "num_books": num_books,
        "num_authors": num_authors,
        "num_visits": request.session['num_visits']
    }

    return render(request, "catalog/index.html", context=context)


# def literary_format_list_view(request: HttpRequest) -> HttpResponse:
#     literary_format_list = LiteraryFormat.objects.filter(name__startswith="q")
#     context = {
#       "literary_format_list": literary_format_list
#     }
#     return render(request, "catalog/literary_format_list.html", context=context)


class LiteraryFormatListView(generic.ListView):
    model = LiteraryFormat
    template_name = "catalog/literary_format_list.html"
    context_object_name = "literary_format_list"
    paginate_by = 5



class BooksListView(generic.ListView):
    model = Book
    queryset = Book.objects.select_related("format")
    paginate_by = 5


class AuthorListView(generic.ListView):
    model = Author
    paginate_by = 5



# def book_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
#     book = Book.objects.get(id=pk)
#     context = {
#       "book": book,   
#     }
#     return render(request, "catalog/book_detail.html", context)


class BookDetailView(generic.DetailView):
    model = Book


class AuthorDetailView(generic.DetailView):
    model = Author