import { defineStore } from "pinia";
import { ref } from "vue";

// 認證 store（將在後續任務中完整實作）
export const useAuthStore = defineStore("auth", () => {
  const isAuthenticated = ref(false);
  const user = ref(null);
  const token = ref("");

  // 認證相關方法將在後續任務中實作
  const login = async (credentials: any) => {
    // TODO: 實作 SSO 登入邏輯
  };

  const logout = async () => {
    // TODO: 實作登出邏輯
  };

  const refreshToken = async () => {
    // TODO: 實作 token 刷新邏輯
  };

  return {
    isAuthenticated,
    user,
    token,
    login,
    logout,
    refreshToken,
  };
});
