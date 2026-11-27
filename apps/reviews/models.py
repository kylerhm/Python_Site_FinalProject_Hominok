from django.db import models
from django.conf import settings
from django.urls import reverse
from apps.ads.models import Ad


class Review(models.Model):
    """Review for an ad."""

    ad = models.ForeignKey(
        Ad,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="Объявление",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="Автор отзыва",
    )
    rating = models.PositiveSmallIntegerField(
        "Рейтинг",
        choices=[(i, str(i)) for i in range(1, 6)],
    )
    comment = models.TextField("Комментарий", blank=True, default="")
    created_at = models.DateTimeField("Создано", auto_now_add=True)

    class Meta:
        verbose_name = "отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]
        unique_together = ["ad", "author"]

    def __str__(self):
        return f"Review by {self.author.username} on {self.ad.title}"
