import type { Post } from "../types/blog";
import { API_BASE_URL } from "./client";

export interface PostDetail extends Post {
  body: string;
  comments: Comment[];
}

export async function fetchPostDetail(postId: number): Promise<PostDetail> {
  const response = await fetch(`${API_BASE_URL}/posts/${postId}/`);

  if (!response.ok) {
    throw new Error("Failed to fetch post");
  }

  return response.json();
}

export async function createComment(
  postId: number,
  author: string,
  text: string
): Promise<Comment> {
  const response = await fetch(
    `${API_BASE_URL}/posts/${postId}/comments/`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ author, text }),
    }
  );

  if (!response.ok) {
    throw new Error("Failed to create comment");
  }

  return response.json();
}
