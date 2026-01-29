import pytest
from blog.models import Post
from blog.services.comment_service import create_comment


@pytest.mark.django_db
def test_create_comment_sets_flagged_false_for_safe_text():
    post = Post.objects.create(title="Test", body="Body")

    comment = create_comment(
        post=post,
        author="Alice",
        text="Nice post",
    )

    assert comment.flagged is False


@pytest.mark.django_db
def test_create_comment_sets_flagged_true_for_spam_text():
    post = Post.objects.create(title="Test", body="Body")

    comment = create_comment(
        post=post,
        author="Bob",
        text="This is spam",
    )

    assert comment.flagged is True
