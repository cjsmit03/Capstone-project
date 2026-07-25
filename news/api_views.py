from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Article
from .permissions import RolePermission
from .serializers import ArticleSerializer


class ArticleList(generics.ListCreateAPIView):

    queryset = Article.objects.filter(
        approved=True
    )

    serializer_class = ArticleSerializer

    permission_classes = [
        RolePermission,
    ]

    def perform_create(self, serializer):

        serializer.save(
            author=self.request.user,
            approved=False,
        )


class ArticleDetail(generics.RetrieveUpdateDestroyAPIView):

    queryset = Article.objects.all()

    serializer_class = ArticleSerializer

    permission_classes = [
        RolePermission,
    ]

    def perform_update(self, serializer):

        article = self.get_object()

        if (
            self.request.user.role == "journalist"
            and article.author != self.request.user
        ):
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(
                "You may only edit your own articles."
            )

        serializer.save()

    def perform_destroy(self, instance):

        if self.request.user.role != "editor":
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(
                "Only editors may delete articles."
            )

        instance.delete()


class SubscribedArticles(APIView):

    permission_classes = [
        IsAuthenticated,
    ]

    def get(self, request):

        publishers = request.user.publisher_subscriptions.all()

        journalists = request.user.journalist_subscriptions.all()

        queryset = Article.objects.filter(
            approved=True
        ).filter(
            publisher__in=publishers
        ) | Article.objects.filter(
            approved=True,
            author__in=journalists,
        )

        serializer = ArticleSerializer(
            queryset.distinct(),
            many=True,
        )

        return Response(
            serializer.data
        )


class ApprovedEndpoint(APIView):

    def post(self, request):

        return Response(
            {
                "status": "logged",
                "data": request.data,
            }
        )
