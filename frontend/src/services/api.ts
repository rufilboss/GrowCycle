import axios from 'axios';

// API base URL
const API_BASE_URL = 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor to include auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('growcycle_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Add response interceptor to handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('growcycle_token');
      localStorage.removeItem('growcycle_user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  login: (email: string, password: string) =>
    api.post('/api/auth/login', { email, password }),
  
  register: (userData: any) =>
    api.post('/api/auth/register', userData),
  
  getCurrentUser: () =>
    api.get('/api/auth/me'),
  
  updateProfile: (profileData: any) =>
    api.put('/api/auth/me', profileData),
  
  changePassword: (passwordData: any) =>
    api.post('/api/auth/change-password', passwordData),
  
  logout: () =>
    api.post('/api/auth/logout'),
};

// Systems API
export const systemsAPI = {
  getSystems: () =>
    api.get('/api/systems/'),
  
  createSystem: (systemData: any) =>
    api.post('/api/systems/', systemData),
  
  getSystem: (id: number) =>
    api.get(`/api/systems/${id}`),
  
  updateSystem: (id: number, systemData: any) =>
    api.put(`/api/systems/${id}`, systemData),
  
  deleteSystem: (id: number) =>
    api.delete(`/api/systems/${id}`),
};

// Tasks API
export const tasksAPI = {
  getTasks: () =>
    api.get('/api/tasks/'),
  
  createTask: (taskData: any) =>
    api.post('/api/tasks/', taskData),
  
  getTask: (id: number) =>
    api.get(`/api/tasks/${id}`),
  
  updateTask: (id: number, taskData: any) =>
    api.put(`/api/tasks/${id}`, taskData),
  
  deleteTask: (id: number) =>
    api.delete(`/api/tasks/${id}`),
};

// Progress API
export const progressAPI = {
  getProgress: () =>
    api.get('/api/progress/'),
  
  recordProgress: (progressData: any) =>
    api.post('/api/progress/', progressData),
  
  getProgressByDate: (date: string) =>
    api.get(`/api/progress/date/${date}`),
};

// Whiteboard API
export const whiteboardAPI = {
  getItems: () =>
    api.get('/api/whiteboard/'),
  
  createItem: (itemData: any) =>
    api.post('/api/whiteboard/', itemData),
  
  updateItem: (id: number, itemData: any) =>
    api.put(`/api/whiteboard/${id}`, itemData),
  
  deleteItem: (id: number) =>
    api.delete(`/api/whiteboard/${id}`),
};

export default api; 