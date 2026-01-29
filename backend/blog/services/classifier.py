"""
Comment classification service.

This module is intentionally isolated so we can:
- Start with simple rules
- Later swap in an LLM or external API
- Test classification independently of Django views/models
"""

from enum import Enum


class ClassificationResult(str, Enum):
    SAFE = "safe"
    NEEDS_REVIEW = "needs_review"


class CommentClassifier:
    """
    A simple, rule-based classifier.

    In a real system, this could be replaced with:
    - OpenAI / HuggingFace models
    - Internal ML service
    - Async background job
    """

    FLAGGED_KEYWORDS = {
        "spam",
        "scam",
        "fraud",
        "hate",
        "abuse",
    }

    def classify(self, text: str) -> ClassificationResult:
        """
        Classify comment text as SAFE or NEEDS_REVIEW.
        """
        normalized_text = text.lower()

        for keyword in self.FLAGGED_KEYWORDS:
            if keyword in normalized_text:
                return ClassificationResult.NEEDS_REVIEW

        return ClassificationResult.SAFE
