from django.urls import path

from . import api_views

urlpatterns = [

    path(
        "articles/",
        api_views.ArticleList.as_view(),
    ),

    path(
        "articles/subscribed/",
        api_views.SubscribedArticles.as_view(),
    ),

    path(
        "articles/<int:pk>/",
        api_views.ArticleDetail.as_view(),
    ),

    path(
        "approved/",
        api_views.ApprovedEndpoint.as_view(),
    ),

]
