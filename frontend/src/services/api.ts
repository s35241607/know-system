import axios from "axios";

// Axios 實例配置
const api = axios.create({
  baseURL: "/api/v1",
  timeout: 10000,
  headers: {
    "Content-Type": "application/json",
  },
});

// 請求攔截器（將在認證系統實作時完善）
api.interceptors.request.use(
  (config) => {
    // TODO: 添加 JWT token
    // const token = localStorage.getItem('token')
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`
    // }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  },
);

// 回應攔截器（將在錯誤處理實作時完善）
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    // TODO: 統一錯誤處理
    // if (error.response?.status === 401) {
    //   // 處理未授權錯誤
    // }
    return Promise.reject(error);
  },
);

export default api;
