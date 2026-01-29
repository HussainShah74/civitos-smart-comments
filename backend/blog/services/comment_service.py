"""
Service responsible for comment-related business logic.
"""

from blog.models import Comment, Post
from blog.services.classifier import CommentClassifier, ClassificationResult


def create_comment(
    *,
    post: Post,
    author: str,
    text: str,
) -> Comment:
    """
    Create a comment and classify it before saving.
    """

    classifier = CommentClassifier()
    classification = classifier.classify(text)

    comment = Comment.objects.create(
        post=post,
        author=author,
        text=text,
        flagged=(classification == ClassificationResult.NEEDS_REVIEW),
    )

    return comment
