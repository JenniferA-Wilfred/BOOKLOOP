from django import forms
from .models import Book, BorrowRequest

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "edition", "copies", "category",
                  "description", "exchange_type", "status"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "edition": forms.NumberInput(attrs={"min": 1, "max": 50}),
            "copies": forms.NumberInput(attrs={"min": 1, "max": 20}),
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
        if len(value) not in (10, 13) or not (value[:-1].isdigit() and (value[-1].isdigit() or value[-1] == "X")):
            raise forms.ValidationError("Enter a 10-digit or 13-digit ISBN.")
        return value

class BorrowRequestForm(forms.ModelForm):
    class Meta:
        model = BorrowRequest
        fields = ["request_type", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 4, "placeholder": "Introduce yourself and explain your request..."})}

    def clean_message(self):
        value = self.cleaned_data["message"].strip()
        if len(value) < 10:
            raise forms.ValidationError("Please enter at least 10 characters.")
        return value
