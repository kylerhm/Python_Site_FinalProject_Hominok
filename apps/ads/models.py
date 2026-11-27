from django.db import models
from django.conf import settings
from django.urls import reverse


class Category(models.Model):
    """Category for clothing ads."""

    name = models.CharField("Название категории", max_length=100)
    description = models.TextField("Описание", blank=True, default="")

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("ads:home")


class Ad(models.Model):
    """Ad for clothing rental."""

    title = models.CharField("Заголовок", max_length=200)
    description = models.TextField("Описание")
    price = models.DecimalField("Стоимость аренды", max_digits=10, decimal_places=2)
    location = models.CharField("Местоположение", max_length=200)
    contact_info = models.TextField("Контактная информация", blank=True, default="")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ads",
        verbose_name="Автор",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ads",
        verbose_name="Категория",
    )
    image = models.ImageField(
        "Изображение",
        upload_to="ads/",
        blank=True,
        null=True,
    )
    is_approved = models.BooleanField("Одобрено", default=False)
    is_active = models.BooleanField("Активно", default=True)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name = "объявление"
        verbose_name_plural = "Объявления"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["title"]),
            models.Index(fields=["location"]),
            models.Index(fields=["is_approved", "is_active"]),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("ads:detail", kwargs={"pk": self.pk})

    @property
    def average_rating(self):
        """Calculate average rating for this ad."""
        reviews = self.reviews.all()
        if not reviews:
            return 0
        return sum(r.rating for r in reviews) / len(reviews)

    @property
    def rating_count(self):
        """Count of reviews for this ad."""
        return self.reviews.count()
