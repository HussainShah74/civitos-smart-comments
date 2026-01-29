import { useState } from "react";
import PostList from "./components/PostList";
import PostDetail from "./components/PostDetail";

const App = () => {
  const [selectedPostId, setSelectedPostId] = useState<number | null>(null);

  return (
    <div style={{ padding: "2rem" }}>
      <h1>Smart Comments</h1>

      {selectedPostId === null ? (
        <PostList onSelectPost={setSelectedPostId} />
      ) : (
        <PostDetail
          postId={selectedPostId}
          onBack={() => setSelectedPostId(null)}
        />
      )}
    </div>
  );
};

export default App;
