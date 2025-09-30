#!/usr/bin/env python3
"""
环境变量管理工具
Environment Variables Manager Tool
"""

import os
import json
import argparse
from typing import Dict, List, Optional


class EnvManager:
    """环境变量管理器"""
    
    def __init__(self):
        self.env_vars = dict(os.environ)
        self.sensitive_keywords = ['KEY', 'TOKEN', 'PASSWORD', 'SECRET', 'CREDENTIAL']
    
    def is_sensitive(self, key: str) -> bool:
        """检查是否为敏感环境变量"""
        return any(keyword in key.upper() for keyword in self.sensitive_keywords)
    
    def get_all_vars(self) -> Dict[str, str]:
        """获取所有环境变量"""
        return self.env_vars.copy()
    
    def search_vars(self, pattern: str) -> Dict[str, str]:
        """搜索包含特定模式的环境变量"""
        pattern_lower = pattern.lower()
        result = {}
        
        for key, value in self.env_vars.items():
            if (pattern_lower in key.lower() or 
                pattern_lower in value.lower()):
                result[key] = value
        
        return result
    
    def get_var(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """获取特定环境变量"""
        return self.env_vars.get(key, default)
    
    def display_vars(self, vars_dict: Dict[str, str], max_length: int = 80, hide_sensitive: bool = True):
        """显示环境变量"""
        print(f"环境变量 (共 {len(vars_dict)} 个):")
        print("=" * 60)
        
        for key in sorted(vars_dict.keys()):
            value = vars_dict[key]
            
            if hide_sensitive and self.is_sensitive(key):
                display_value = "[HIDDEN - 敏感信息]"
            elif len(value) > max_length:
                display_value = value[:max_length-3] + "..."
            else:
                display_value = value
            
            print(f"{key}: {display_value}")
    
    def save_to_file(self, filename: str, vars_dict: Optional[Dict[str, str]] = None, 
                     hide_sensitive: bool = True) -> bool:
        """保存环境变量到文件"""
        if vars_dict is None:
            vars_dict = self.env_vars
        
        try:
            output_vars = {}
            for key, value in vars_dict.items():
                if hide_sensitive and self.is_sensitive(key):
                    output_vars[key] = "[HIDDEN]"
                else:
                    output_vars[key] = value
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(output_vars, f, indent=2, ensure_ascii=False)
            
            print(f"环境变量已保存到: {filename}")
            return True
        except Exception as e:
            print(f"保存失败: {e}")
            return False
    
    def get_statistics(self) -> Dict[str, any]:
        """获取环境变量统计信息"""
        total_vars = len(self.env_vars)
        sensitive_vars = sum(1 for key in self.env_vars.keys() if self.is_sensitive(key))
        avg_key_length = sum(len(k) for k in self.env_vars.keys()) / total_vars if total_vars > 0 else 0
        avg_value_length = sum(len(v) for v in self.env_vars.values()) / total_vars if total_vars > 0 else 0
        
        return {
            'total_vars': total_vars,
            'sensitive_vars': sensitive_vars,
            'avg_key_length': avg_key_length,
            'avg_value_length': avg_value_length
        }
    
    def display_statistics(self):
        """显示统计信息"""
        stats = self.get_statistics()
        print("\n统计信息:")
        print("-" * 30)
        print(f"总环境变量数: {stats['total_vars']}")
        print(f"敏感变量数: {stats['sensitive_vars']}")
        print(f"平均键名长度: {stats['avg_key_length']:.1f} 字符")
        print(f"平均值长度: {stats['avg_value_length']:.1f} 字符")
    
    def display_path_breakdown(self):
        """显示PATH环境变量的详细信息"""
        path_var = self.get_var('PATH')
        if path_var:
            paths = path_var.split(':')
            print(f"\nPATH 环境变量包含 {len(paths)} 个目录:")
            print("-" * 40)
            for i, path in enumerate(paths, 1):
                print(f"{i:2d}. {path}")


def main():
    parser = argparse.ArgumentParser(description='环境变量管理工具')
    parser.add_argument('--search', '-s', help='搜索包含指定文本的环境变量')
    parser.add_argument('--get', '-g', help='获取指定的环境变量')
    parser.add_argument('--save', help='保存环境变量到JSON文件')
    parser.add_argument('--show-sensitive', action='store_true', help='显示敏感信息')
    parser.add_argument('--max-length', type=int, default=80, help='显示值的最大长度')
    parser.add_argument('--stats', action='store_true', help='显示统计信息')
    parser.add_argument('--path', action='store_true', help='显示PATH详细信息')
    
    args = parser.parse_args()
    
    env_manager = EnvManager()
    
    if args.get:
        # 获取特定环境变量
        value = env_manager.get_var(args.get)
        if value is not None:
            if env_manager.is_sensitive(args.get) and not args.show_sensitive:
                print(f"{args.get}: [HIDDEN - 敏感信息]")
            else:
                print(f"{args.get}: {value}")
        else:
            print(f"环境变量 '{args.get}' 不存在")
    
    elif args.search:
        # 搜索环境变量
        results = env_manager.search_vars(args.search)
        if results:
            print(f"搜索 '{args.search}' 的结果:")
            env_manager.display_vars(results, args.max_length, not args.show_sensitive)
        else:
            print(f"未找到包含 '{args.search}' 的环境变量")
    
    else:
        # 显示所有环境变量
        all_vars = env_manager.get_all_vars()
        env_manager.display_vars(all_vars, args.max_length, not args.show_sensitive)
    
    if args.save:
        # 保存到文件
        vars_to_save = env_manager.search_vars(args.search) if args.search else env_manager.get_all_vars()
        env_manager.save_to_file(args.save, vars_to_save, not args.show_sensitive)
    
    if args.stats:
        # 显示统计信息
        env_manager.display_statistics()
    
    if args.path:
        # 显示PATH详细信息
        env_manager.display_path_breakdown()


if __name__ == "__main__":
    main()