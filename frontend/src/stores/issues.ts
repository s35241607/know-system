import { defineStore } from "pinia";
import { ref } from "vue";

// 議題 store（將在後續任務中完整實作）
export const useIssueStore = defineStore("issues", () => {
  const issues = ref([]);
  const currentIssue = ref(null);
  const loading = ref(false);

  // 議題相關方法將在後續任務中實作
  const fetchIssues = async (params?: any) => {
    // TODO: 實作議題列表獲取
  };

  const fetchIssue = async (id: string) => {
    // TODO: 實作單一議題獲取
  };

  const createIssue = async (issueData: any) => {
    // TODO: 實作議題建立
  };

  const updateIssue = async (id: string, updateData: any) => {
    // TODO: 實作議題更新
  };

  return {
    issues,
    currentIssue,
    loading,
    fetchIssues,
    fetchIssue,
    createIssue,
    updateIssue,
  };
});
