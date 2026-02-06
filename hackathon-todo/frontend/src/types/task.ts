// Task type definition
export interface Task {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  status: 'pending' | 'in_process' | 'completed';
  priority: 'high' | 'medium' | 'low';
  due_date?: string; // ISO string format
  completed_at?: string; // ISO string format
  created_at: string; // ISO string format
  updated_at: string; // ISO string format
}

// User type definition
export interface User {
  id: string;
  name: string;
  email: string;
  created_at: string; // ISO string format
  updated_at: string; // ISO string format
  last_login?: string; // ISO string format
}