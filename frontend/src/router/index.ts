import { createRouter, createWebHistory } from "vue-router";
import type { RouteRecordRaw } from "vue-router";

// 路由定義（將在後續任務中擴展）
const routes: RouteRecordRaw[] = [
  {
    path: "/",
    name: "Home",
    component: () => import("@/views/HomeView.vue"),
  },
  // 其他路由將在後續任務中添加：
  // - /issues - 議題列表
  // - /issues/:id - 議題詳情
  // - /issues/new - 建立議題
  // - /login - 登入頁面
  // - /profile - 使用者資料
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// 路由守衛將在認證系統實作時添加
// router.beforeEach((to, from, next) => {
//   // 檢查認證狀態
//   next()
// })

export default router;
