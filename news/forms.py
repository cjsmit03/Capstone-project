from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Article
from .models import CustomUser
from .models import Newsletter
from .models import Publisher


class RegisterForm(UserCreationForm):

    class Meta:
        model = CustomUser

        fields = (
            "username",
            "email",
            "role",
            "password1",
            "password2",
        )


class ArticleForm(forms.ModelForm):

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user and user.role == "journalist":
            self.fields["publisher"].queryset = (
                Publisher.objects.filter(journalists=user)
            )

    class Meta:
        model = Article

        fields = (
            "title",
            "content",
            "publisher",
        )


class NewsletterForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["articles"].queryset = (
            Article.objects.filter(approved=True)
        )

    class Meta:
        model = Newsletter

        fields = (
            "title",
            "description",
            "articles",
        )


class PublisherForm(forms.ModelForm):

    class Meta:
        model = Publisher

        fields = (
            "name",
            "description",
            "editors",
            "journalists",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["journalists"].queryset = (
            CustomUser.objects.filter(role="journalist")
        )

        self.fields["editors"].queryset = (
            CustomUser.objects.filter(role="editor")
        )
