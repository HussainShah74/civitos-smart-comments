export interface Post {
  id: number;
  title: string;
  created_at: string;
}

export interface Comment {
  id: number;
  author: string;
  text: string;
  flagged: boolean;
  created_at: string;
}
