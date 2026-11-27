import os
from django import forms
from django.core.exceptions import ValidationError
from .models import Ad


def validate_image_file_extension(value):
    """Validate that uploaded file is an image."""
    if not value.name.endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
        raise ValidationError("Поддерживаются только изображения (jpg, jpeg, png, gif, webp).")


def validate_file_size(value):
    """Validate file size (max 5MB)."""
    max_size = 5 * 1024 * 1024  # 5MB
    if value.size > max_size:
        raise ValidationError(f"Размер файла не должен превышать 5 МБ.")


class AdForm(forms.ModelForm):
    """Form for creating and editing ads."""

    class Meta:
        model = Ad
        fields = ["title", "description", "price", "location", "contact_info", "category", "image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Например: Вечернее платье"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Опишите ваш предмет..."}),
            "price": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Стоимость аренды в день"}),
            "location": forms.TextInput(attrs={"class": "form-control", "placeholder": "Город, адрес"}),
            "contact_info": forms.TextInput(attrs={"class": "form-control", "placeholder": "Телефон или email для связи"}),
            "category": forms.Select(attrs={"class": "form-control"}),
            "image": forms.FileInput(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['image'].validators = [validate_image_file_extension, validate_file_size]

    def clean_price(self):
        """Validate price is positive."""
        price = self.cleaned_data.get('price')
        if price and price <= 0:
            raise ValidationError("Цена должна быть больше нуля.")
        return price

    def clean_title(self):
        """Clean and validate title."""
        title = self.cleaned_data.get('title')
        if title:
            title = title.strip()
            if len(title) < 5:
                raise ValidationError("Заголовок должен содержать минимум 5 символов.")
            if len(title) > 200:
                raise ValidationError("Заголовок не должен превышать 200 символов.")
        return title

    def clean_description(self):
        """Clean and validate description."""
        description = self.cleaned_data.get('description')
        if description:
            description = description.strip()
            if len(description) < 20:
                raise ValidationError("Описание должно содержать минимум 20 символов.")
        return description
