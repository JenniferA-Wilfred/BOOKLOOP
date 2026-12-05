from django import forms
from .models import Book, BorrowRequest


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            "title",
            "author",
            "isbn",
            "edition",
            "copies",
            "category",
            "description",
            "exchange_type",
            "status",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "required": True,
                "maxlength": 160,
                "placeholder": "Enter book title",
            }),
            "author": forms.TextInput(attrs={
                "required": True,
                "maxlength": 120,
                "placeholder": "Enter author name",
            }),
            "isbn": forms.TextInput(attrs={
                "required": True,
                "pattern": r"([0-9]{9}[0-9Xx]|[0-9]{13})",
                "placeholder": "10 or 13 digit ISBN",
            }),
            "edition": forms.NumberInput(attrs={
                "min": 1,
                "max": 50,
            }),
            "copies": forms.NumberInput(attrs={
                "min": 1,
                "max": 20,
            }),
            "description": forms.Textarea(attrs={
                "rows": 4,
            }),
        }

    def clean_title(self):
        value = self.cleaned_data["title"].strip()
        if not value:
            raise forms.ValidationError("Book title cannot be empty.")
        return value

    def clean_author(self):
        value = self.cleaned_data["author"].strip()
        if not value:
            raise forms.ValidationError("Author name cannot be empty.")
        return value

    def clean_isbn(self):
        value = self.cleaned_data["isbn"].replace("-", "").replace(" ", "").upper()

        valid_isbn10 = (
            len(value) == 10
            and value[:9].isdigit()
            and (value[9].isdigit() or value[9] == "X")
        )

        valid_isbn13 = len(value) == 13 and value.isdigit()

        if not (valid_isbn10 or valid_isbn13):
            raise forms.ValidationError(
                "Enter a valid 10-digit or 13-digit ISBN."
            )

        return value


class BorrowRequestForm(forms.ModelForm):
    class Meta:
        model = BorrowRequest
        fields = ["request_type", "message"]

        widgets = {
            "message": forms.Textarea(attrs={
                "rows": 4,
                "minlength": 10,
                "maxlength": 500,
                "required": True,
                "placeholder": "Introduce yourself and explain your request...",
            })
        }

    def clean_message(self):
        value = self.cleaned_data["message"].strip()

        if len(value) < 10:
            raise forms.ValidationError(
                "Please enter at least 10 characters."
            )

        return value
