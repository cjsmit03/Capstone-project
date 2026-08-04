from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.mail import send_mail
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

import requests

from .forms import ArticleForm, NewsletterForm, RegisterForm
from .models import Article, Newsletter
from .forms import PublisherForm
from .models import CustomUser
from .models import Publisher


def home(request):
    """Display the home page."""
    return render(request, "news/home.html")


def register(request):
    """Register a new user account."""

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(
        request,
        "news/register.html",
        {"form": form},
    )


def login_user(request):
    """Authenticate and log in a user."""

    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST,
        )

        if form.is_valid():
            login(
                request,
                form.get_user(),
            )
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(
        request,
        "news/login.html",
        {"form": form},
    )


@login_required
def article_list(request):
    """Display all approved articles."""

    articles = Article.objects.filter(
        approved=True
    )

    return render(
        request,
        "news/article_list.html",
        {"articles": articles},
    )


@login_required
def article_detail(request, pk):
    """Display a single article."""

    article = get_object_or_404(
        Article,
        pk=pk,
    )

    return render(
        request,
        "news/article_detail.html",
        {"article": article},
    )


@login_required
def newsletter_list(request):
    """Display all newsletters."""

    newsletters = Newsletter.objects.all()

    return render(
        request,
        "news/newsletter_list.html",
        {"newsletters": newsletters},
    )


@login_required
def article_create(request):
    """Create a new article."""

    if request.user.role != "journalist":
        return HttpResponseForbidden(
            "Only journalists can create articles."
        )

    if request.method == "POST":
        form = ArticleForm(
            request.POST,
            user=request.user,
        )

        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()

            messages.success(
                request,
                "Article created.",
            )

            return redirect(
                "article_detail",
                article.pk,
            )
    else:
        form = ArticleForm(
            user=request.user,
        )

    return render(
        request,
        "news/article_form.html",
        {
            "form": form,
            "title": "Create Article",
        },
    )


@login_required
def article_edit(request, pk):
    """Edit an existing article."""

    article = get_object_or_404(
        Article,
        pk=pk,
    )

    if (
        request.user != article.author
        and request.user.role != "editor"
    ):
        return HttpResponseForbidden()

    if request.method == "POST":
        form = ArticleForm(
            request.POST,
            instance=article,
            user=request.user,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Article updated.",
            )

            return redirect(
                "article_detail",
                article.pk,
            )
    else:
        form = ArticleForm(
            instance=article,
            user=request.user,
        )

    return render(
        request,
        "news/article_form.html",
        {
            "form": form,
            "title": "Edit Article",
        },
    )


@login_required
def article_delete(request, pk):
    """Delete an article."""

    article = get_object_or_404(
        Article,
        pk=pk,
    )

    if (
        request.user != article.author
        and request.user.role != "editor"
    ):
        return HttpResponseForbidden()

    article.delete()

    messages.success(
        request,
        "Article deleted.",
    )

    return redirect("article_list")


@login_required
def pending_articles(request):
    """Display articles awaiting editor approval."""

    if request.user.role != "editor":
        return HttpResponseForbidden()

    articles = Article.objects.filter(
        approved=False
    )

    return render(
        request,
        "news/pending_articles.html",
        {"articles": articles},
    )


@login_required
def approve_article(request, pk):
    """Approve an article and notify subscribers."""

    if request.user.role != "editor":
        return HttpResponseForbidden()

    article = get_object_or_404(
        Article,
        pk=pk,
    )

    article.approved = True
    article.save()

    recipients = []

    for user in article.author.followers.all():
        recipients.append(user.email)

    if article.publisher:
        for user in article.publisher.subscribers.all():
            recipients.append(user.email)

    recipients = list(
        set(filter(None, recipients))
    )

    if recipients:
        message = f"""
        Hello,

        A new article has been published.

        Title:
        {article.title}

        Publisher:
        {article.publisher}

        Content:
        {article.content}

        You are receiving this email because you subscribed to this publisher or journalist.

        News Portal Team
        """

        send_mail(
            subject=f"New article: {article.title}",
            message=message,
            from_email=None,
            recipient_list=recipients,
            fail_silently=True,
        )

    try:
        requests.post(
            "http://127.0.0.1:8000/api/approved/",
            json={
                "article": article.id,
                "title": article.title,
            },
            timeout=3,
        )
    except Exception:
        pass

    messages.success(
        request,
        "Article approved.",
    )

    return redirect("pending_articles")


@login_required
def newsletter_create(request):
    """Create a new newsletter."""

    if request.user.role != "journalist":
        return HttpResponseForbidden()

    if request.method == "POST":
        form = NewsletterForm(request.POST)

        if form.is_valid():
            newsletter = form.save(commit=False)
            newsletter.author = request.user
            newsletter.save()
            form.save_m2m()

            messages.success(
                request,
                "Newsletter created.",
            )

            return redirect("newsletter_list")
    else:
        form = NewsletterForm()

    return render(
        request,
        "news/newsletter_form.html",
        {
            "form": form,
            "title": "Create Newsletter",
        },
    )


@login_required
def newsletter_edit(request, pk):
    """Edit an existing newsletter."""

    newsletter = get_object_or_404(
        Newsletter,
        pk=pk,
    )

    if (
        request.user != newsletter.author
        and request.user.role != "editor"
    ):
        return HttpResponseForbidden()

    if request.method == "POST":
        form = NewsletterForm(
            request.POST,
            instance=newsletter,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Newsletter updated.",
            )

            return redirect("newsletter_list")
    else:
        form = NewsletterForm(
            instance=newsletter,
        )

    return render(
        request,
        "news/newsletter_form.html",
        {
            "form": form,
            "title": "Edit Newsletter",
        },
    )


@login_required
def newsletter_delete(request, pk):
    """Delete a newsletter."""

    newsletter = get_object_or_404(
        Newsletter,
        pk=pk,
    )

    if (
        request.user != newsletter.author
        and request.user.role != "editor"
    ):
        return HttpResponseForbidden()

    newsletter.delete()

    messages.success(
        request,
        "Newsletter deleted.",
    )

    return redirect("newsletter_list")

@login_required
def publisher_list(request):

    publishers = Publisher.objects.all()

    return render(
        request,
        "news/publisher_list.html",
        {"publishers": publishers},
    )


@login_required
def publisher_create(request):

    if request.user.role != "editor":
        return HttpResponseForbidden()

    if request.method == "POST":
        form = PublisherForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Publisher created.")
            return redirect("publisher_list")

    else:
        form = PublisherForm()

    return render(
        request,
        "news/publisher_form.html",
        {
            "form": form,
            "title": "Create Publisher",
        },
    )


@login_required
def subscribe_publisher(request, pk):

    publisher = get_object_or_404(
        Publisher,
        pk=pk,
    )

    request.user.publisher_subscriptions.add(
        publisher,
    )

    messages.success(
        request,
        "Subscription successful.",
    )

    return redirect("publisher_list")


@login_required
def subscribe_journalist(request, pk):

    journalist = get_object_or_404(
        CustomUser,
        pk=pk,
    )

    request.user.journalist_subscriptions.add(
        journalist,
    )

    messages.success(
        request,
        "Subscription successful.",
    )

    return redirect("home")


@login_required
def newsletter_detail(request, pk):
    newsletter = get_object_or_404(
        Newsletter,
        pk=pk,
    )

    return render(
        request,
        "news/newsletter_detail.html",
        {"newsletter": newsletter},
    )
