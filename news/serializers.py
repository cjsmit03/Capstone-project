from rest_framework import serializers

from .models import Article
from .models import CustomUser
from .models import Newsletter
from .models import Publisher


class PublisherSerializer(serializers.ModelSerializer):
    """Serializer used for publisher objects."""

    class Meta:
        """Configure the publisher serializer."""

        model = Publisher

        fields = [
            "id",
            "name",
            "description",
        ]


class UserSerializer(serializers.ModelSerializer):
    """Serializer used for user objects."""

    class Meta:
        """Configure the user serializer."""

        model = CustomUser

        fields = [
            "id",
            "username",
            "email",
            "role",
        ]


class NewsletterSerializer(serializers.ModelSerializer):
    """Serializer used for newsletter objects."""

    author = UserSerializer(read_only=True)

    class Meta:
        """Configure the newsletter serializer."""

        model = Newsletter

        fields = [
            "id",
            "title",
            "description",
            "created_at",
            "author",
            "articles",
        ]

        read_only_fields = [
            "created_at",
            "author",
        ]


class ArticleSerializer(serializers.ModelSerializer):
    """Serializer used for article objects."""

    author = UserSerializer(read_only=True)

    publisher_name = serializers.CharField(
        source="publisher.name",
        read_only=True,
    )

    class Meta:
        """Configure the article serializer."""

        model = Article

        fields = [
            "id",
            "title",
            "content",
            "author",
            "publisher",
            "publisher_name",
            "created_at",
            "approved",
        ]

        read_only_fields = [
            "author",
            "created_at",
            "approved",
        ]
