import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
});

// Add token to all requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Add response interceptor to handle errors globally
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token might be expired, redirect to login
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login'; // Redirect to login page
    }
    return Promise.reject(error);
  }
);

export const taskAPI = {
  // Get all tasks
  getAll: (params?: { status?: string; priority?: string; limit?: number; offset?: number }) =>
    api.get('/api/tasks', { params }),

  // Create a new task
  create: (data: { title: string; description?: string; priority?: string; due_date?: string }) =>
    api.post('/api/tasks', data),

  // Update a task
  update: (id: string, data: Partial<{ title: string; description?: string; status?: string; priority?: string; due_date?: string }>) =>
    api.put(`/api/tasks/${id}`, data),

  // Delete a task
  delete: (id: string) => api.delete(`/api/tasks/${id}`),

  // Toggle task completion
  toggleComplete: (id: string) => api.patch(`/api/tasks/${id}/complete`),

  // Get a specific task
  getById: (id: string) => api.get(`/api/tasks/${id}`),
};

export default api;