from django.shortcuts import render


def book_detail(request):
    template = 'catalog/book_detail.html'
    book = {'title': 'Каштанка', 'author': 'А. П. Чехов', 'year': 1887}
    context = {'book': book}
    return render(request, template, context)
