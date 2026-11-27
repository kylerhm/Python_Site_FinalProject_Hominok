import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from apps.ads.models import Ad, Category

User = get_user_model()


@pytest.mark.django_db
class TestAds:
    """Tests for ads functionality."""

    def setup_method(self):
        """Create test data."""
        self.category = Category.objects.create(name="Платья")
        self.user = User.objects.create_user(
            username="aduser", password="AdPass123!", email="ad@test.com"
        )
        self.staff_user = User.objects.create_superuser(
            username="moderator", password="ModPass123!", email="mod@test.com"
        )

    def test_home_page(self, client):
        """Test home page loads."""
        Ad.objects.create(
            title="Test Ad",
            description="Test description",
            price=100,
            location="Moscow",
            owner=self.user,
            is_approved=True,
            is_active=True,
        )
        response = client.get(reverse("ads:home"))
        assert response.status_code == 200
        assert "ads/home.html" in [t.name for t in response.templates]

    def test_create_ad_requires_login(self, client):
        """Test that creating ad requires login."""
        response = client.get(reverse("ads:create"))
        assert response.status_code == 302  # Redirect to login

    def test_create_ad_success(self, client):
        """Test creating an ad."""
        client.login(username="aduser", password="AdPass123!")
        response = client.post(
            reverse("ads:create"),
            {
                "title": "Вечернее платье",
                "description": "Элегантное платье для вечерних мероприятий",
                "price": 1500,
                "location": "Москва",
                "contact_info": "+7 (999) 123-45-67",
                "category": self.category.pk,
            },
        )
        assert response.status_code == 302
        ad = Ad.objects.last()
        assert ad is not None
        assert ad.title == "Вечернее платье"
        assert ad.is_approved is False  # Requires moderation

    def test_ad_detail(self, client):
        """Test ad detail page."""
        ad = Ad.objects.create(
            title="Детали",
            description="Тест",
            price=100,
            location="СПб",
            owner=self.user,
            is_approved=True,
            is_active=True,
        )
        response = client.get(reverse("ads:detail", kwargs={"pk": ad.pk}))
        assert response.status_code == 200
        assert "ads/detail.html" in [t.name for t in response.templates]

    def test_edit_own_ad(self, client):
        """Test editing own ad."""
        ad = Ad.objects.create(
            title="Оригинал",
            description="Тест",
            price=100,
            location="Мск",
            owner=self.user,
            is_approved=True,
            is_active=True,
        )
        client.login(username="aduser", password="AdPass123!")
        response = client.post(
            reverse("ads:edit", kwargs={"pk": ad.pk}),
            {
                "title": "Измененный заголовок",
                "description": "Новое описание объявления",
                "price": 200,
                "location": "Новая локация",
                "contact_info": "new@test.com",
                "category": self.category.pk,
            },
        )
        ad.refresh_from_db()
        assert ad.title == "Измененный заголовок"

    def test_cannot_edit_other_ad(self, client):
        """Test that user cannot edit another user's ad."""
        other_user = User.objects.create_user(
            username="other", password="OtherPass123!"
        )
        ad = Ad.objects.create(
            title="Чужое объявление",
            description="Тест",
            price=100,
            location="Мск",
            owner=other_user,
            is_approved=True,
            is_active=True,
        )
        client.login(username="aduser", password="AdPass123!")
        response = client.post(
            reverse("ads:edit", kwargs={"pk": ad.pk}),
            {"title": "Вор", "description": "Тест", "price": 1, "location": "Мск"},
        )
        ad.refresh_from_db()
        assert ad.title != "Вор"

    def test_delete_own_ad(self, client):
        """Test deleting own ad."""
        ad = Ad.objects.create(
            title="Удаляемое",
            description="Тест",
            price=100,
            location="Мск",
            owner=self.user,
            is_approved=True,
            is_active=True,
        )
        client.login(username="aduser", password="AdPass123!")
        response = client.post(reverse("ads:delete", kwargs={"pk": ad.pk}))
        ad.refresh_from_db()
        assert ad.is_active is False

    def test_search_ads(self, client):
        """Test searching ads."""
        Ad.objects.create(
            title="Платье вечернее",
            description="Красивое платье",
            price=1500,
            location="Москва",
            owner=self.user,
            is_approved=True,
            is_active=True,
        )
        response = client.get(reverse("ads:search"), {"q": "платье"})
        assert response.status_code == 200
        assert "ads/search.html" in [t.name for t in response.templates]

    def test_search_by_location(self, client):
        """Test searching by location."""
        Ad.objects.create(
            title="Тест",
            description="Тест",
            price=100,
            location="Санкт-Петербург",
            owner=self.user,
            is_approved=True,
            is_active=True,
        )
        response = client.get(reverse("ads:search"), {"location": "Санкт-Петербург"})
        assert response.status_code == 200


@pytest.mark.django_db
class TestModeration:
    """Tests for moderation functionality."""

    def setup_method(self):
        """Create test data."""
        self.moderator = User.objects.create_superuser(
            username="mod", password="ModPass123!", email="mod@test.com"
        )
        self.ad = Ad.objects.create(
            title="На модерации",
            description="Тест",
            price=100,
            location="Мск",
            owner=User.objects.create_user("user1", password="UserPass123!"),
            is_approved=False,
        )

    def test_moderation_panel_requires_staff(self, client):
        """Test that moderation panel requires staff."""
        client.login(username="user1", password="UserPass123!")
        response = client.get(reverse("ads:moderate"))
        assert response.status_code == 302

    def test_approve_ad(self, client):
        """Test approving an ad."""
        client.login(username="mod", password="ModPass123!")
        response = client.post(
            reverse("ads:moderate"),
            {"ad_id": self.ad.pk, "action": "approve"},
        )
        self.ad.refresh_from_db()
        assert self.ad.is_approved is True

    def test_delete_ad_via_moderation(self, client):
        """Test deleting an ad via moderation."""
        client.login(username="mod", password="ModPass123!")
        ad_id = self.ad.pk
        response = client.post(
            reverse("ads:moderate"),
            {"ad_id": ad_id, "action": "reject"},
        )
        assert Ad.objects.filter(pk=ad_id).exists() is False
