import { useEffect, useState } from "react";
import { fetchPosts } from "../api/posts";
import type { Post } from "../types/blog";

interface Props {
  onSelectPost: (postId: number) => void;
}

const PostList = ({ onSelectPost }: Props) => {
  const [posts, setPosts] = useState<Post[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchPosts()
      .then(setPosts)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading posts...</p>;
  if (error) return <p style={{ color: "red" }}>{error}</p>;

  return (
    <div>
      <h2>Posts</h2>
      <ul>
        {posts.map((post) => (
          <li
            key={post.id}
            style={{ cursor: "pointer", marginBottom: "0.5rem" }}
            onClick={() => onSelectPost(post.id)}
          >
            <strong>{post.title}</strong>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default PostList;
