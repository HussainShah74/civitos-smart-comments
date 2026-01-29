import { useEffect, useState } from "react";
import { fetchPostDetail, createComment } from "../api/postDetail";
import type { Comment } from "../types/blog";

interface Props {
  postId: number;
  onBack: () => void;
}

const PostDetail = ({ postId, onBack }: Props) => {
  const [post, setPost] = useState<any>(null);
  const [author, setAuthor] = useState("");
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPostDetail(postId)
      .then(setPost)
      .finally(() => setLoading(false));
  }, [postId]);

  const handleSubmit = async () => {
    if (!author || !text) return;

    const newComment = await createComment(postId, author, text);
    setPost({
      ...post,
      comments: [...post.comments, newComment],
    });

    setAuthor("");
    setText("");
  };

  if (loading) return <p>Loading post...</p>;
  if (!post) return null;

  return (
    <div>
      <button onClick={onBack}>← Back</button>

      <h2>{post.title}</h2>
      <p>{post.body}</p>

      <h3>Comments</h3>

      <ul>
        {post.comments.map((comment: Comment) => (
          <li
            key={comment.id}
            style={{
              marginBottom: "0.75rem",
              padding: "0.5rem",
              backgroundColor: comment.flagged ? "#ffe6e6" : "#f4f4f4",
              borderLeft: comment.flagged
                ? "4px solid red"
                : "4px solid transparent",
            }}
          >
            <strong>{comment.author}</strong>: {comment.text}
            {comment.flagged && (
              <div style={{ color: "red", fontSize: "0.8rem" }}>
                Flagged for review
              </div>
            )}
          </li>
        ))}
      </ul>

      <h4>Add Comment</h4>
      <input
        placeholder="Author"
        value={author}
        onChange={(e) => setAuthor(e.target.value)}
      />
      <br />
      <textarea
        placeholder="Comment text"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <br />
      <button onClick={handleSubmit}>Submit</button>
    </div>
  );
};

export default PostDetail;
