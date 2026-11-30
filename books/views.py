from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import BookForm, BorrowRequestForm
from .models import Book, BorrowRequest

def book_list(request):
    books = Book.objects.select_related("owner").all()
    category = request.GET.get("category", "").strip()
    query = request.GET.get("q", "").strip()
    if category:
        books = books.filter(category__iexact=category)
    if query:
        books = books.filter(title__icontains=query) | books.filter(author__icontains=query)
    paginator = Paginator(books.distinct(), 5)
    page_obj = paginator.get_page(request.GET.get("page"))
    categories = Book.objects.values_list("category", flat=True).distinct()
    return render(request, "books/book_list.html", {
        "page_obj": page_obj, "categories": categories,
        "selected_category": category, "search_query": query,
    })

def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related("owner"), pk=pk)
    form = BorrowRequestForm()
    return render(request, "books/book_detail.html", {"book": book, "form": form})

@login_required
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            messages.success(request, "Your book has been listed.")
            return redirect(book.get_absolute_url())
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form, "heading": "List a book"})

@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if book.owner != request.user:
        messages.error(request, "You can only edit your own listings.")
        return redirect("books:book_detail", pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book listing updated.")
            return redirect(book.get_absolute_url())
    else:
        form = BookForm(instance=book)
    return render(request, "books/book_form.html", {"form": form, "heading": "Edit listing"})

@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if book.owner != request.user:
        messages.error(request, "You can only delete your own listings.")
        return redirect("books:book_detail", pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Book listing deleted.")
        return redirect("books:book_list")
    return render(request, "books/book_confirm_delete.html", {"book": book})

@login_required
def borrow_request(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if book.owner == request.user:
        messages.error(request, "You cannot request your own book.")
        return redirect(book.get_absolute_url())
    if book.status != "available":
        messages.error(request, "This book is not currently available.")
        return redirect(book.get_absolute_url())
    if request.method == "POST":
        form = BorrowRequestForm(request.POST)
        if form.is_valid():
            borrow = form.save(commit=False)
            borrow.book = book
            borrow.requester = request.user
            try:
                borrow.save()
                messages.success(request, "Your request has been sent to the book owner.")
            except IntegrityError:
                messages.error(request, "You have already sent a request for this book.")
            return redirect(book.get_absolute_url())
    else:
        form = BorrowRequestForm()
    return render(request, "books/borrow_request.html", {"form": form, "book": book})
