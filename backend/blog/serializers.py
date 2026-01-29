from rest_framework import serializers
from blog.models import Post, Comment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            "author",
            "text",
            "flagged",
            "created_at",
        ]


class PostListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for listing posts.
    """

    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "created_at",
        ]


class PostDetailSerializer(serializers.ModelSerializer):
    """
    Detailed post view including comments.
    """

    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "body",
            "created_at",
            "comments",
        ]


class CreateCommentSerializer(serializers.Serializer):
    """
    Input serializer for creating comments.
    """

    author = serializers.CharField(max_length=100)
    text = serializers.CharField()
