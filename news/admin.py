from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Article
from .models import CustomUser
from .models import Newsletter
from .models import Publisher


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "email",
        "role",
        "is_staff",
    )

    list_filter = (
        "role",
        "is_staff",
    )

    search_fields = (
        "username",
        "email",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "News Information",
            {
                "fields": (
                    "role",
                    "publisher_subscriptions",
                    "journalist_subscriptions",
                )
            },
        ),
    )


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "description",
    )

    search_fields = (
        "name",
    )

    filter_horizontal = (
        "editors",
        "journalists",
    )


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "author",
        "publisher",
        "approved",
        "created_at",
    )

    list_filter = (
        "approved",
        "publisher",
    )

    search_fields = (
        "title",
        "content",
    )


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "author",
        "created_at",
    )
