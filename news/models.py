from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models


ROLE_CHOICES = (
    ("reader", "Reader"),
    ("journalist", "Journalist"),
    ("editor", "Editor"),
)


class Publisher(models.Model):
    """Represents a news publisher."""

    name = models.CharField(max_length=100, unique=True)

    description = models.TextField(blank=True)

    editors = models.ManyToManyField(
        "CustomUser",
        blank=True,
        related_name="editor_publishers",
    )

    journalists = models.ManyToManyField(
        "CustomUser",
        blank=True,
        related_name="journalist_publishers",
    )

    class Meta:
        """Configure the Publisher model."""

        ordering = ["name"]
        verbose_name_plural = "Publishers"

    def __str__(self):
        """Return the publisher name."""
        return self.name


class CustomUser(AbstractUser):
    """Custom user model with application-specific roles and subscriptions."""

    email = models.EmailField(
        unique=True,
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="reader",
    )

    publisher_subscriptions = models.ManyToManyField(
        Publisher,
        blank=True,
        related_name="subscribers",
    )

    journalist_subscriptions = models.ManyToManyField(
        "self",
        blank=True,
        symmetrical=False,
        related_name="followers",
    )

    @property
    def is_reader(self):
        """Return True if the user is a reader."""
        return self.role == "reader"

    @property
    def is_journalist(self):
        """Return True if the user is a journalist."""
        return self.role == "journalist"

    @property
    def is_editor(self):
        """Return True if the user is an editor."""
        return self.role == "editor"

    def __str__(self):
        """Return the username."""
        return self.username

    def save(self, *args, **kwargs):
        """
        Save the user and remove subscriptions that are not
        applicable to the selected role.
        """
        super().save(*args, **kwargs)

        if self.role == "reader":
            self.journalist_subscriptions.clear()

        elif self.role == "journalist":
            self.publisher_subscriptions.clear()

        elif self.role == "editor":
            self.publisher_subscriptions.clear()
            self.journalist_subscriptions.clear()


class Article(models.Model):
    """Represents an article submitted by a journalist."""

    title = models.CharField(max_length=200)

    content = models.TextField()

    author = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="articles",
    )

    publisher = models.ForeignKey(
        Publisher,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="articles",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    approved = models.BooleanField(default=False)

    class Meta:
        """Configure the Article model."""

        ordering = ["-created_at"]

    def clean(self):
        """Validate the article before saving."""

        author = getattr(self, "author", None)

        if author is None and self.publisher is None:
            raise ValidationError(
                "An article must have at least an author or a publisher."
            )

    def __str__(self):
        """Return the article title."""
        return self.title


class Newsletter(models.Model):
    """Represents a newsletter created by a journalist."""

    title = models.CharField(max_length=200)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    author = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="newsletters",
    )

    articles = models.ManyToManyField(
        Article,
        blank=True,
        related_name="newsletters",
    )

    class Meta:
        """Configure the Newsletter model."""

        ordering = ["-created_at"]

    def clean(self):
        """Validate the newsletter title."""

        if not self.title.strip():
            raise ValidationError(
                "Newsletter title cannot be empty."
            )

    def __str__(self):
        """Return the newsletter title."""
        return self.title
