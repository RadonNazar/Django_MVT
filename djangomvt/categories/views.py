from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import CategoryForm
from .models import Category


def add_category(request):
    """
    Створення нової категорії.
    Показує форму, зберігає дані, працює з TinyMCE та CropperJS.
    """

    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("categories:show_categories")
    else:
        form = CategoryForm()

    return render(request, "add_category.html", {"form": form})

def show_categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})