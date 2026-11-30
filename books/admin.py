from django.contrib import admin
from .models import Book, BorrowRequest

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "owner", "status", "created_at")
    list_filter = ("status", "category", "exchange_type")
    search_fields = ("title", "author", "isbn")

@admin.register(BorrowRequest)
class BorrowRequestAdmin(admin.ModelAdmin):
    list_display = ("book", "requester", "request_type", "status", "created_at")
    list_filter = ("status", "request_type")
