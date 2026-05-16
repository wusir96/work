#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库操作模块
"""

class Database:
    def __init__(self, config):
        self.config = config
        self.connection = None
    
    def connect(self):
        """连接数据库"""
        print(f"连接到数据库: {self.config['database']}")
    
    def close(self):
        """关闭数据库连接"""
        print("关闭数据库连接")
    
    def get_version(self):
        """C4分支新增：获取数据库版本"""
        return "MySQL 8.0"
