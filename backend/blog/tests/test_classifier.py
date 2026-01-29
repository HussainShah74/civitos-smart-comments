from blog.services.classifier import CommentClassifier, ClassificationResult


def test_classifier_marks_safe_text_as_safe():
    classifier = CommentClassifier()

    result = classifier.classify("This is a normal comment")

    assert result == ClassificationResult.SAFE


def test_classifier_flags_spam_text():
    classifier = CommentClassifier()

    result = classifier.classify("This looks like spam content")

    assert result == ClassificationResult.NEEDS_REVIEW
