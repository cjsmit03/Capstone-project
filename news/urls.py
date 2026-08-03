from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Authentication
    path("register/", views.register, name="register"),
    path("login/", views.login_user, name="login"),
    path(
        "logout/",
        LogoutView.as_view(next_page="home"),
        name="logout",
    ),

    # Articles
    path("articles/", views.article_list, name="article_list"),
    path(
        "articles/<int:pk>/",
        views.article_detail,
        name="article_detail",
    ),
    path(
        "articles/create/",
        views.article_create,
        name="article_create",
    ),
    path(
        "articles/<int:pk>/edit/",
        views.article_edit,
        name="article_edit",
    ),
    path(
        "articles/<int:pk>/delete/",
        views.article_delete,
        name="article_delete",
    ),

    # Article approval
    path(
        "approve/",
        views.pending_articles,
        name="pending_articles",
    ),
    path(
        "approve/<int:pk>/",
        views.approve_article,
        name="approve_article",
    ),

    # Newsletters
    path(
        "newsletters/",
        views.newsletter_list,
        name="newsletter_list",
    ),
    path(
        "newsletters/<int:pk>/",
        views.newsletter_detail,
        name="newsletter_detail",
    ),
    path(
        "newsletters/create/",
        views.newsletter_create,
        name="newsletter_create",
    ),
    path(
        "newsletters/<int:pk>/edit/",
        views.newsletter_edit,
        name="newsletter_edit",
    ),
    path(
        "newsletters/<int:pk>/delete/",
        views.newsletter_delete,
        name="newsletter_delete",
    ),

    # Publishers
    path(
        "publishers/",
        views.publisher_list,
        name="publisher_list",
    ),
    path(
        "publishers/create/",
        views.publisher_create,
        name="publisher_create",
    ),
    path(
        "publishers/<int:pk>/subscribe/",
        views.subscribe_publisher,
        name="subscribe_publisher",
    ),

    # Journalists
    path(
        "journalists/<int:pk>/subscribe/",
        views.subscribe_journalist,
        name="subscribe_journalist",
    ),
]
