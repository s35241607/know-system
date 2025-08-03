import { defineStore } from "pinia";
import { ref } from "vue";

// WebSocket store（將在後續任務中完整實作）
export const useWebSocketStore = defineStore("websocket", () => {
  const isConnected = ref(false);
  const socket = ref(null);

  // WebSocket 相關方法將在後續任務中實作
  const connect = async (room: string) => {
    // TODO: 實作 WebSocket 連線
  };

  const disconnect = () => {
    // TODO: 實作 WebSocket 斷線
  };

  const sendMessage = (message: any) => {
    // TODO: 實作訊息發送
  };

  return {
    isConnected,
    socket,
    connect,
    disconnect,
    sendMessage,
  };
});
