import type { Post } from "../types/blog";
import { API_BASE_URL } from "./client";


export async function fetchPosts(): Promise<Post[]> {
  const response = await fetch(`${API_BASE_URL}/posts/`);

  if (!response.ok) {
    throw new Error("Failed to fetch posts");
  }

  return response.json();
}
