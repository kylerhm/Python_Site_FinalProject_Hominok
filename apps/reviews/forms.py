from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    """Form for creating reviews."""

    class Meta:
        model = Review
        fields = ["rating", "comment"]
        widgets = {
            "rating": forms.Select(choices=[(i, f"{i} звезд") for i in range(1, 6)], attrs={"class": "form-select"}),
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Ваш отзыв..."}),
        }
