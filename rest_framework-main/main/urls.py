from django.urls import path
from main import views

urlpatterns = [
    path("authors/", views.authors),
    path("authors/<int:pk>/", views.author_detail),
    path("books/", views.books),
    path("books/<int:pk>/", views.book_detail),
    path("articles/", views.articles),
    path("articles/<int:pk>/", views.article_detail),
]
