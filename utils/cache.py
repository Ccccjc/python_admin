# utils/cache.py
from django.core.cache import cache
import json


class RedisCache:
    @staticmethod
    def set(key, value, timeout=None):
        """存储数据到缓存（自动序列化）"""
        # 将列表/字典转为 JSON 字符串存储
        cache.set(key, json.dumps(value), timeout=timeout)

    @staticmethod
    def get(key):
        """从缓存获取数据（自动反序列化）"""
        data = cache.get(key)
        return json.loads(data) if data else None

    @staticmethod
    def delete(key):
        """删除缓存"""
        cache.delete(key)


# 实例化工具类，全局使用
redis_cache = RedisCache()