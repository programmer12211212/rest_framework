import json
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Author, Book, Article


@api_view(["GET", "POST"])
def authors(request):
    if request.method == "GET":
        data = list(Author.objects.values())
        return Response(data)

    if request.method == "POST":
        body = request.data
        a = Author.objects.create(
            name=body["name"],
            bio=body.get("bio", "")
        )
        return Response({"id": a.id, "message": "author yaratildi"})


@api_view(["GET", "PUT", "DELETE"])
def author_detail(request, pk):
    try:
        a = Author.objects.get(id=pk)
    except Author.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    if request.method == "GET":
        return Response({"id": a.id, "name": a.name, "bio": a.bio})

    if request.method == "PUT":
        body = request.data
        a.name = body["name"]
        a.bio = body.get("bio", "")
        a.save()
        return Response({"message": "yangilandi"})

    if request.method == "DELETE":
        a.delete()
        return Response({"message": "ochrildi"})


@api_view(["GET", "POST"])
def books(request):
    if request.method == "GET":
        data = []
        for b in Book.objects.all():
            data.append({
                "id": b.id,
                "title": b.title,
                "author_id": b.author_id,
                "pages": b.pages
            })
        return Response(data)

    if request.method == "POST":
        body = request.data
        b = Book.objects.create(
            title=body["title"],
            author_id=body["author_id"],
            pages=body.get("pages", 0)
        )
        return Response({"id": b.id, "message": "yaratildi"})


@api_view(["GET", "PUT", "DELETE"])
def book_detail(request, pk):
    try:
        b = Book.objects.get(id=pk)
    except Book.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    if request.method == "GET":
        return Response({
            "id": b.id,
            "title": b.title,
            "author_id": b.author_id,
            "pages": b.pages
        })

    if request.method == "PUT":
        body = request.data
        b.title = body["title"]
        b.author_id = body["author_id"]
        b.pages = body.get("pages", 0)
        b.save()
        return Response({"message": "yangilandi"})

    if request.method == "DELETE":
        b.delete()
        return Response({"message": "ochirilldi"})


@api_view(["GET", "POST"])
def articles(request):
    if request.method == "GET":
        data = list(Article.objects.values())
        return Response(data)

    if request.method == "POST":
        body = request.data
        a = Article.objects.create(
            title=body["title"],
            content=body["content"],
            author_id=body["author_id"]
        )
        return Response({"id": a.id, "message": "yaratildi"})


@api_view(["GET", "PUT", "DELETE"])
def article_detail(request, pk):
    try:
        a = Article.objects.get(id=pk)
    except Article.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    if request.method == "GET":
        return Response({
            "id": a.id,
            "title": a.title,
            "content": a.content,
            "author_id": a.author_id
        })

    if request.method == "PUT":
        body = request.data
        a.title = body["title"]
        a.content = body["content"]
        a.author_id = body["author_id"]
        a.save()
        return Response({"message": "yangilandi"})

    if request.method == "DELETE":
        a.delete()
        return Response({"message": "ochirildi"})
