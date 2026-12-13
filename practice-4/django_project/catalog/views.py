from django.shortcuts import render


def book_detail(request):
    book = {"title": "Каштанка", "author": "А. П. Чехов", "year": 1887}
    return render(request, "book_detail.html", {"book": book})
