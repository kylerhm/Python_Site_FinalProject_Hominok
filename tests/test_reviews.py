import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from apps.ads.models import Ad
from apps.reviews.models import Review

User = get_user_model()


@pytest.mark.django_db
class TestReviews:
    """Tests for reviews functionality."""

    def setup_method(self):
        """Create test data."""
        self.user = User.objects.create_user(
            username="reviewer", password="ReviewPass123!", email="review@test.com"
        )
        self.ad = Ad.objects.create(
            title="Платье",
            description="Красивое платье",
            price=1000,
            location="Москва",
            owner=User.objects.create_user("owner", password="OwnerPass123!"),
            is_approved=True,
            is_active=True,
        )

    def test_create_review_requires_login(self, client):
        """Test that creating review requires login."""
        response = client.get(reverse("reviews:create", kwargs={"ad_pk": self.ad.pk}))
        assert response.status_code == 302

    def test_create_review_success(self, client):
        """Test creating a review."""
        client.login(username="reviewer", password="ReviewPass123!")
        response = client.post(
            reverse("reviews:create", kwargs={"ad_pk": self.ad.pk}),
            {"rating": 5, "comment": "Отличное платье!"},
        )
        assert response.status_code == 302
        assert Review.objects.filter(ad=self.ad, author=self.user).exists()

    def test_review_shows_on_ad_detail(self, client):
        """Test that review appears on ad detail page."""
        Review.objects.create(
            ad=self.ad,
            author=self.user,
            rating=5,
            comment="Превосходно!",
        )
        response = client.get(reverse("ads:detail", kwargs={"pk": self.ad.pk}))
        assert response.status_code == 200
        assert "Превосходно!" in response.content.decode()

    def test_average_rating_calculation(self, client):
        """Test average rating calculation."""
        Review.objects.create(ad=self.ad, author=self.user, rating=4)
        Review.objects.create(
            ad=self.ad,
            author=User.objects.create_user("user2", password="User2Pass123!"),
            rating=2,
        )
        self.ad.refresh_from_db()
        assert self.ad.average_rating == 3.0
