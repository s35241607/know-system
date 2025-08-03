"""
Redis 非同步連線配置
"""
import redis.asyncio as redis
from typing import Optional

from app.core.config import settings


class RedisManager:
    """Redis 連線管理器"""
    
    def __init__(self):
        self._redis: Optional[redis.Redis] = None
    
    async def get_redis(self) -> redis.Redis:
        """取得 Redis 連線"""
        if self._redis is None:
            self._redis = redis.from_url(
                settings.REDIS_URL,
                encoding="utf-8",
                decode_responses=True,
                socket_keepalive=True,
                socket_keepalive_options={},
                health_check_interval=30,
            )
        return self._redis
    
    async def close(self):
        """關閉 Redis 連線"""
        if self._redis:
            await self._redis.close()
            self._redis = None


# 全域 Redis 管理器實例
redis_manager = RedisManager()


async def get_redis() -> redis.Redis:
    """
    Redis 依賴注入函數
    用於 FastAPI 依賴注入系統
    """
    return await redis_manager.get_redis()