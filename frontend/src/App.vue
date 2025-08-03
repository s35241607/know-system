<template>
  <v-app>
    <v-app-bar app color="primary" dark>
      <v-app-bar-title>議題追蹤系統</v-app-bar-title>
      <v-spacer></v-spacer>
      <!-- 導航選單將在後續任務中實作 -->
    </v-app-bar>

    <v-main>
      <v-container fluid>
        <router-view />
      </v-container>
    </v-main>
  </v-app>
</template>

<script setup lang="ts">
// 應用程式主要元件
// 認證和全域狀態管理將在後續任務中實作
</script>

<style scoped>
/* 全域樣式將在後續任務中添加 */
</style>