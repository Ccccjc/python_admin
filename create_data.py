import os
import django

# 配置 Django 环境（关键：让脚本识别 Django 项目）
os.environ.setdefault('DJANGO_SETTINGS_MODULE', '你的项目名.settings')  # 替换为你的项目 settings 路径
django.setup()

# 导入模型
from django.contrib.auth.models import User
# from yourapp.models import 你的模型

def create_test_data():
    # 创建用户示例
    username = 'temp_user'
    if not User.objects.filter(username=username).exists():
        User.objects.create_user(
            username=username,
            password='temp123',
            email='temp@example.com'
        )
        print(f'创建成功：{username}')
    else:
        print(f'{username} 已存在')

if __name__ == '__main__':
    create_test_data()