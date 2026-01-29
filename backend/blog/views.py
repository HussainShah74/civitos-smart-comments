from rest_framework import generics, status
from rest_framework.response import Response

from blog.models import Post
from blog.serializers import (
    PostListSerializer,
    PostDetailSerializer,
    CreateCommentSerializer,
    CommentSerializer,
)
from blog.services.comment_service import create_comment


class PostListView(generics.ListAPIView):
    """
    GET /api/posts/
    """

    queryset = Post.objects.all().order_by("-created_at")
    serializer_class = PostListSerializer


class PostDetailView(generics.RetrieveAPIView):
    """
    GET /api/posts/{id}/
    """

    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer


class CreateCommentView(generics.GenericAPIView):
    """
    POST /api/posts/{id}/comments/
    """

    serializer_class = CreateCommentSerializer

    def post(self, request, pk: int):
        post = generics.get_object_or_404(Post, pk=pk)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        comment = create_comment(
            post=post,
            author=serializer.validated_data["author"],
            text=serializer.validated_data["text"],
        )

        return Response(
            CommentSerializer(comment).data,
            status=status.HTTP_201_CREATED,
        )
