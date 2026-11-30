from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.db import models
from django.urls import reverse

isbn_validator = RegexValidator(
    regex=r"^(?:\d{9}[\dX]|\d{13})$",
    message="Enter a valid 10-digit or 13-digit ISBN (hyphens and spaces are not accepted).",
)

class Book(models.Model):
    STATUS_CHOICES = [
        ("available", "Available"),
        ("reserved", "Reserved"),
        ("borrowed", "Borrowed"),
    ]
    EXCHANGE_CHOICES = [
        ("lend", "Lend"),
        ("swap", "Swap"),
        ("both", "Lend or Swap"),
    ]

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="books")
    title = models.CharField(max_length=160)
    author = models.CharField(max_length=120)
    isbn = models.CharField(max_length=13, validators=[isbn_validator])
    edition = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(50)])
    copies = models.PositiveSmallIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(20)])
    category = models.CharField(max_length=60, default="Other")
    description = models.TextField(blank=True)
    exchange_type = models.CharField(max_length=10, choices=EXCHANGE_CHOICES, default="lend")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="available")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} by {self.author}"

    def get_absolute_url(self):
        return reverse("books:book_detail", kwargs={"pk": self.pk})


class BorrowRequest(models.Model):
    REQUEST_CHOICES = [("borrow", "Borrow"), ("swap", "Swap")]
    STATUS_CHOICES = [("pending", "Pending"), ("approved", "Approved"), ("declined", "Declined")]

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="requests")
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="book_requests")
    request_type = models.CharField(max_length=10, choices=REQUEST_CHOICES)
    message = models.TextField(max_length=500)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["book", "requester"], name="one_request_per_user_per_book")
        ]

    def __str__(self):
        return f"{self.requester} - {self.book.title}"
