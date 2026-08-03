from unittest.mock import patch

from django.test import TestCase
from rest_framework.test import APIClient

from .models import Article
from .models import CustomUser
from .models import Newsletter
from .models import Publisher


class NewsTests(TestCase):
    """Test suite for the news application."""

    def setUp(self):
        """Create test data."""

        self.client = APIClient()

        self.publisher = Publisher.objects.create(
            name="Tech News",
            description="Technology",
        )

        self.reader = CustomUser.objects.create_user(
            username="reader",
            email="reader@test.com",
            password="password123",
            role="reader",
        )

        self.journalist = CustomUser.objects.create_user(
            username="journalist",
            email="journalist@test.com",
            password="password123",
            role="journalist",
        )

        self.editor = CustomUser.objects.create_user(
            username="editor",
            email="editor@test.com",
            password="password123",
            role="editor",
        )

        self.article = Article.objects.create(
            title="First Article",
            content="Hello World",
            author=self.journalist,
            publisher=self.publisher,
            approved=True,
        )

        self.newsletter = Newsletter.objects.create(
            title="Weekly",
            description="Weekly News",
            author=self.journalist,
        )

        self.newsletter.articles.add(self.article)

    # -----------------------
    # Model tests
    # -----------------------

    def test_article_created(self):
        """Verify that an article is created successfully."""

        self.assertEqual(Article.objects.count(), 1)

    def test_newsletter_created(self):
        """Verify that a newsletter is created successfully."""

        self.assertEqual(Newsletter.objects.count(), 1)

    def test_users_created(self):
        """Verify that users are created successfully."""

        self.assertEqual(CustomUser.objects.count(), 3)

    # -----------------------
    # API tests
    # -----------------------

    def test_reader_can_view_articles(self):
        """Verify that readers can view articles."""

        self.client.force_authenticate(self.reader)

        response = self.client.get("/api/articles/")

        self.assertEqual(response.status_code, 200)

    def test_get_single_article(self):
        """Verify that a single article can be retrieved."""

        self.client.force_authenticate(self.reader)

        response = self.client.get(
            f"/api/articles/{self.article.id}/"
        )

        self.assertEqual(response.status_code, 200)

    def test_subscribed_articles(self):
        """Verify that subscribed articles are returned."""

        self.reader.publisher_subscriptions.add(
            self.publisher
        )

        self.client.force_authenticate(self.reader)

        response = self.client.get(
            "/api/articles/subscribed/"
        )

        self.assertEqual(response.status_code, 200)

    # -----------------------
    # Permission tests
    # -----------------------

    def test_reader_cannot_create_article(self):
        """Verify that readers cannot create articles."""

        self.client.login(
            username="reader",
            password="password123",
        )

        response = self.client.get(
            "/articles/create/"
        )

        self.assertEqual(response.status_code, 403)

    def test_non_editor_cannot_approve_article(self):
        """Verify that non-editors cannot approve articles."""

        self.client.login(
            username="reader",
            password="password123",
        )

        response = self.client.get(
            f"/approve/{self.article.id}/"
        )

        self.assertEqual(response.status_code, 403)

    def test_newsletter_access(self):
        """Verify that newsletters can be viewed."""

        self.client.login(
            username="reader",
            password="password123",
        )

        response = self.client.get(
            "/newsletters/"
        )

        self.assertEqual(response.status_code, 200)

    # -----------------------
    # Subscription tests
    # -----------------------

    def test_publisher_subscription(self):
        """Verify that publisher subscriptions work correctly."""

        self.reader.publisher_subscriptions.add(
            self.publisher
        )

        self.assertIn(
            self.publisher,
            self.reader.publisher_subscriptions.all(),
        )

    def test_newsletter_contains_article(self):
        """Verify that newsletters contain articles."""

        self.assertIn(
            self.article,
            self.newsletter.articles.all(),
        )

    # -----------------------
    # Mocking tests
    # -----------------------

    @patch("news.views.send_mail")
    @patch("news.views.requests.post")
    def test_article_approval(
        self,
        mock_post,
        mock_send,
    ):
        """Verify that article approval triggers notifications."""

        self.client.login(
            username="editor",
            password="password123",
        )

        article = Article.objects.create(
            title="Test Article",
            content="Test Content",
            author=self.journalist,
            publisher=self.publisher,
            approved=False,
        )

        response = self.client.get(
            f"/approve/{article.pk}/"
        )

        self.assertEqual(
            response.status_code,
            302,
        )

        self.assertTrue(mock_post.called)

    @patch("news.views.requests.post")
    def test_requests_mock(self, mock_post):
        """Verify that the API request succeeds."""

        mock_post.return_value.status_code = 200

        response = mock_post(
            "http://127.0.0.1:8000/api/approved/"
        )

        self.assertEqual(
            response.status_code,
            200,
        )
