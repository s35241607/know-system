// TypeScript 類型定義
// 將在後續任務中定義各種介面和類型

export interface User {
  id: string;
  email: string;
  name: string;
  avatar_url?: string;
  role: "user" | "admin";
  is_online: boolean;
  last_seen: string;
  created_at: string;
  updated_at: string;
}

export interface Issue {
  id: string;
  title: string;
  description: string;
  status: "open" | "closed";
  priority: "low" | "medium" | "high" | "urgent";
  author_id: string;
  assignee_id?: string;
  created_at: string;
  updated_at: string;
  closed_at?: string;
}

export interface Comment {
  id: string;
  issue_id: string;
  author_id: string;
  parent_id?: string;
  content: string;
  is_edited: boolean;
  created_at: string;
  updated_at: string;
}

export interface Tag {
  id: string;
  name: string;
  color: string;
  description?: string;
  created_at: string;
}

export interface Attachment {
  id: string;
  issue_id: string;
  uploaded_by: string;
  filename: string;
  original_filename: string;
  mime_type: string;
  file_size: number;
  file_path: string;
  created_at: string;
}
