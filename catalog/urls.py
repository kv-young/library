from django.urls import path
from catalog import views

urlpatterns = [
    path("", views.index, name="index"),
    # path("literary-formats/", views.literary_format_list_view, name="literary-format-list"),
    path("literary-formats/", views.LiteraryFormatListView.as_view(), name="literary-format-list"),
    path("books/", views.BooksListView.as_view(), name="book-list"),
    path("books/<int:pk>/", views.BookDetailView.as_view(), name="book-detail"),
    path("authors/", views.AuthorListView.as_view(), name="author-list"),
    path("authors/<int:pk>/", views.AuthorDetailView.as_view(), name="author-detail"),
]

app_name = "catalog"
