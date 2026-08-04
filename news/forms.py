from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Article
from .models import CustomUser
from .models import Newsletter
from .models import Publisher


class RegisterForm(UserCreationForm):
    """Form used to register new users."""

    class Meta:
        """Configure the registration form."""

        model = CustomUser

        fields = (
            "username",
            "email",
            "role",
            "password1",
            "password2",
        )


class ArticleForm(forms.ModelForm):
    """Form used to create and edit articles."""

    def __init__(self, *args, user=None, **kwargs):
        """Restrict publishers to those assigned to a journalist."""
        super().__init__(*args, **kwargs)

        if user and user.role == "journalist":
            self.fields["publisher"].queryset = (
                Publisher.objects.filter(journalists=user)
            )

    class Meta:
        """Configure the article form."""

        model = Article

        fields = (
            "title",
            "content",
            "publisher",
        )


class NewsletterForm(forms.ModelForm):
    """Form used to create and edit newsletters."""

    def __init__(self, *args, **kwargs):
        """Restrict newsletter articles to approved articles."""
        super().__init__(*args, **kwargs)

        self.fields["articles"].queryset = (
            Article.objects.filter(approved=True)
        )

    class Meta:
        """Configure the newsletter form."""

        model = Newsletter

        fields = (
            "title",
            "description",
            "articles",
        )


class PublisherForm(forms.ModelForm):
    """Form used to create and edit publishers."""

    class Meta:
        """Configure the publisher form."""

        model = Publisher

        fields = (
            "name",
            "description",
            "editors",
            "journalists",
        )

    def __init__(self, *args, **kwargs):
        """Restrict users according to their assigned roles."""
        super().__init__(*args, **kwargs)

        self.fields["journalists"].queryset = (
            CustomUser.objects.filter(role="journalist")
        )

        self.fields["editors"].queryset = (
            CustomUser.objects.filter(role="editor")
        )
