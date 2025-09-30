#!/usr/bin/env python3
"""
Python 环境变量操作示例
Examples of working with environment variables in Python
"""

import os

def main():
    print("Python 环境变量操作示例")
    print("=" * 50)
    
    # 方法1: 使用 os.environ (类似字典的对象)
    print("1. 使用 os.environ:")
    print(f"   HOME: {os.environ.get('HOME', '未设置')}")
    print(f"   PATH 长度: {len(os.environ.get('PATH', ''))}")
    print(f"   总环境变量数: {len(os.environ)}")
    
    # 方法2: 使用 os.getenv() (推荐，可以设置默认值)
    print("\n2. 使用 os.getenv():")
    print(f"   SHELL: {os.getenv('SHELL', '默认shell')}")
    print(f"   LANG: {os.getenv('LANG', '未设置语言')}")
    print(f"   USER: {os.getenv('USER', '未知用户')}")
    
    # 方法3: 检查环境变量是否存在
    print("\n3. 检查环境变量是否存在:")
    check_vars = ['HOME', 'PATH', 'OPENAI_API_KEY', 'NONEXISTENT_VAR']
    for var in check_vars:
        if var in os.environ:
            if 'KEY' in var:
                print(f"   {var}: 存在 (已隐藏)")
            else:
                print(f"   {var}: 存在")
        else:
            print(f"   {var}: 不存在")
    
    # 方法4: 获取所有环境变量
    print("\n4. 环境变量统计:")
    all_env = dict(os.environ)
    sensitive_count = sum(1 for key in all_env.keys() 
                         if any(word in key.upper() for word in ['KEY', 'TOKEN', 'PASSWORD']))
    print(f"   总数: {len(all_env)}")
    print(f"   敏感变量: {sensitive_count}")
    
    # 方法5: 设置环境变量 (仅在当前进程中有效)
    print("\n5. 设置环境变量:")
    os.environ['MY_CUSTOM_VAR'] = 'Hello World'
    print(f"   设置 MY_CUSTOM_VAR: {os.getenv('MY_CUSTOM_VAR')}")
    
    # 方法6: 删除环境变量
    print("\n6. 删除环境变量:")
    if 'MY_CUSTOM_VAR' in os.environ:
        del os.environ['MY_CUSTOM_VAR']
        print("   MY_CUSTOM_VAR 已删除")
    
    # 方法7: PATH 环境变量处理
    print("\n7. PATH 环境变量处理:")
    path_var = os.getenv('PATH', '')
    if path_var:
        paths = path_var.split(':')
        print(f"   PATH 包含 {len(paths)} 个目录")
        print("   前3个目录:")
        for i, path in enumerate(paths[:3], 1):
            print(f"     {i}. {path}")
    
    # 方法8: 常用环境变量
    print("\n8. 常用环境变量:")
    common_vars = {
        'HOME': '用户主目录',
        'PATH': '可执行文件搜索路径',
        'SHELL': '默认shell',
        'LANG': '系统语言',
        'PWD': '当前工作目录',
        'USER': '当前用户名'
    }
    
    for var, description in common_vars.items():
        value = os.getenv(var, '未设置')
        if len(value) > 50:
            value = value[:47] + '...'
        print(f"   {var} ({description}): {value}")

if __name__ == "__main__":
    main()