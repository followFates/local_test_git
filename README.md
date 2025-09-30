# Python 环境变量管理工具

这个项目包含了一系列用于管理和操作系统环境变量的Python脚本。

## 文件说明

### 1. `env_examples.py`
基础的环境变量操作示例，展示了：
- 使用 `os.environ` 和 `os.getenv()` 获取环境变量
- 检查环境变量是否存在
- 设置和删除环境变量
- 处理PATH环境变量
- 常用环境变量的获取

### 2. `env_manager.py`
完整的环境变量管理工具，支持命令行参数：
- `--search` / `-s`: 搜索包含指定文本的环境变量
- `--get` / `-g`: 获取指定的环境变量
- `--save`: 保存环境变量到JSON文件
- `--show-sensitive`: 显示敏感信息
- `--stats`: 显示统计信息
- `--path`: 显示PATH详细信息

### 3. `get_env_vars.py`
获取所有环境变量并提供多种显示和保存选项的脚本。

### 4. `show_env.py`
简单的环境变量显示脚本。

## 使用方法

### 基础示例
```bash
python env_examples.py
```

### 环境变量管理工具
```bash
# 显示所有环境变量
python env_manager.py

# 搜索特定环境变量
python env_manager.py --search "PYTHON"

# 获取特定环境变量
python env_manager.py --get "HOME"

# 显示统计信息和PATH详情
python env_manager.py --stats --path

# 保存环境变量到文件
python env_manager.py --save env_backup.json

# 显示敏感信息
python env_manager.py --show-sensitive
```

### 获取所有环境变量
```bash
python get_env_vars.py

# 搜索特定内容
python get_env_vars.py "search_term"
```

## 功能特性

- ✅ 获取所有系统环境变量
- ✅ 搜索和过滤环境变量
- ✅ 自动隐藏敏感信息（API密钥、令牌等）
- ✅ 保存环境变量到JSON文件
- ✅ 显示环境变量统计信息
- ✅ PATH环境变量详细分析
- ✅ 支持中文显示
- ✅ 命令行参数支持

## 安全性

脚本会自动检测并隐藏包含以下关键词的敏感环境变量：
- KEY
- TOKEN
- PASSWORD
- SECRET
- CREDENTIAL

## 系统要求

- Python 3.6+
- 标准库（os, json, argparse）

## 许可证

MIT License