import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()


@pytest.mark.django_db
class TestRegistration:
    """Tests for user registration."""

    def test_register_page_loads(self, client):
        """Test that registration page loads."""
        response = client.get(reverse("accounts:register"))
        assert response.status_code == 200
        assert "accounts/register.html" in [t.name for t in response.templates]

    def test_register_new_user(self, client):
        """Test creating a new user with email."""
        response = client.post(
            reverse("accounts:register"),
            {
                "email": "testuser@example.com",
                "password1": "TestPass123!",
                "password2": "TestPass123!",
            },
        )
        assert response.status_code == 302  # Redirect after success
        # Username is auto-generated from email (testuser)
        assert User.objects.filter(username="testuser").exists()
        user = User.objects.get(username="testuser")
        assert user.email == "testuser@example.com"

    def test_register_password_mismatch(self, client):
        """Test registration with mismatched passwords."""
        response = client.post(
            reverse("accounts:register"),
            {
                "email": "test2@example.com",
                "password1": "TestPass123!",
                "password2": "DifferentPass!",
            },
        )
        assert response.status_code == 200  # Form errors

    def test_register_duplicate_email(self, client):
        """Test registration with duplicate email."""
        User.objects.create_user("existing", "existing@test.com", "TestPass123!")
        response = client.post(
            reverse("accounts:register"),
            {
                "email": "existing@test.com",
                "password1": "TestPass123!",
                "password2": "TestPass123!",
            },
        )
        assert response.status_code == 200  # Form errors


@pytest.mark.django_db
class TestLogin:
    """Tests for user login."""

    def setup_method(self):
        """Create test user."""
        self.user = User.objects.create_user(
            username="loginuser", password="LoginPass123!", email="login@test.com"
        )

    def test_login_page_loads(self, client):
        """Test that login page loads."""
        response = client.get(reverse("accounts:login"))
        assert response.status_code == 200

    def test_login_success(self, client):
        """Test successful login with username/password."""
        response = client.post(
            reverse("accounts:login"),
            {"username": "loginuser", "password": "LoginPass123!"},
        )
        assert response.status_code == 302
        assert "_auth_user_id" in client.session

    def test_login_invalid_credentials(self, client):
        """Test login with wrong password."""
        response = client.post(
            reverse("accounts:login"),
            {"username": "loginuser", "password": "WrongPassword"},
        )
        assert response.status_code == 200

    def test_login_redirects_if_authenticated(self, client):
        """Test that logged-in users are redirected."""
        client.login(username="loginuser", password="LoginPass123!")
        response = client.get(reverse("accounts:login"))
        assert response.status_code == 302


@pytest.mark.django_db
class TestLogout:
    """Tests for user logout."""

    def test_logout(self, client):
        """Test user logout."""
        User.objects.create_user("testuser", password="TestPass123!")
        client.login(username="testuser", password="TestPass123!")
        response = client.post(reverse("accounts:logout"))
        assert response.status_code == 302
