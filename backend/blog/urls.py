from django.urls import path
from blog.views import (
    PostListView,
    PostDetailView,
    CreateCommentView,
)

urlpatterns = [
    path("posts/", PostListView.as_view(), name="post-list"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post-detail"),
    path(
        "posts/<int:pk>/comments/",
        CreateCommentView.as_view(),
        name="create-comment",
    ),
]
