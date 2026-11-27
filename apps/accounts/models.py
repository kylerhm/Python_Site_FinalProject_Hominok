from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """Custom user model with phone and role fields."""

    PHONE_CHOICES = [("renter", "Арендатор"), ("lender", "Арендодатель"), ("both", "Оба")]

    phone = models.CharField(
        "Телефон",
        max_length=20,
        blank=True,
        default="",
    )
    user_type = models.CharField(
        "Тип пользователя",
        max_length=10,
        choices=PHONE_CHOICES,
        default="both",
    )

    class Meta:
        verbose_name = "пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.username
