from django.db import models


class Post(models.Model):
    """
    Represents a blog post that can receive comments.
    Kept intentionally minimal for this exercise.
    """

    title = models.CharField(max_length=255)
    body = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.title


class Comment(models.Model):
    """
    Represents a comment left on a post.

    `flagged` is set by the classification service when a comment
    is created and indicates whether it needs moderator review.
    """

    post = models.ForeignKey(
        Post,
        related_name="comments",
        on_delete=models.CASCADE,
    )

    author = models.CharField(max_length=100)
    text = models.TextField()

    flagged = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
        indexes = [
            models.Index(fields=["flagged"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self) -> str:
        return f"Comment by {self.author} on Post {self.post_id}"
