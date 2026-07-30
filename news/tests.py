from unittest.mock import patch

from django.test import TestCase
from rest_framework.test import APIClient

from .models import Article
from .models import CustomUser
from .models import Newsletter
from .models import Publisher



class NewsTests(TestCase):

    def setUp(self):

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
    # Models
    # -----------------------

    def test_article_created(self):

        self.assertEqual(
            Article.objects.count(),
            1,
        )

    def test_newsletter_created(self):

        self.assertEqual(
            Newsletter.objects.count(),
            1,
        )

    def test_users_created(self):

        self.assertEqual(
            CustomUser.objects.count(),
            3,
        )

    # -----------------------
    # API
    # -----------------------

    def test_reader_can_view_articles(self):

        self.client.force_authenticate(self.reader)

        response = self.client.get("/api/articles/")

        self.assertEqual(response.status_code, 200)

    def test_get_single_article(self):

        self.client.force_authenticate(self.reader)

        response = self.client.get(
            f"/api/articles/{self.article.id}/"
        )

        self.assertEqual(response.status_code, 200)

    def test_subscribed_articles(self):

        self.reader.publisher_subscriptions.add(
            self.publisher
        )

        self.client.force_authenticate(self.reader)

        response = self.client.get(
            "/api/articles/subscribed/"
        )

        self.assertEqual(response.status_code, 200)

    # -----------------------
    # Mocking
    # -----------------------

    @patch("news.views.send_mail")
    def test_send_mail_mock(self, mock_send):

        mock_send(
            "Subject",
            "Body",
            None,
            ["test@test.com"],
        )

        mock_send.assert_called_once()

    @patch("news.views.requests.post")
    def test_requests_mock(self, mock_post):

        mock_post.return_value.status_code = 200

        response = mock_post(
            "http://127.0.0.1:8000/api/approved/"
        )

        self.assertEqual(
            response.status_code,
            200,
        )
