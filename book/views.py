from django.shortcuts import render
from django.http import HttpResponse
from .models import Book


def home(request):
    return render(request, 'home.html')

def about(request):
    books = Book.objects.all()
    return render(request, 'about.html', {'books': books})

def book(request):
    book_it = Book.objects.all()
    return render(request, 'book.html', {'books': book_it})
