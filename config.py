#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件
"""

# 数据库配置
DATABASE = {
    'host': 'localhost',
    'port': 3306,
    'database': 'test_db'
}

# 应用配置
APP_NAME = "Git实验项目-B3合并C4版本"
VERSION = "1.2.0"
BRANCH = "B3-merged-C4"
ENVIRONMENT = "production"
MAX_CONNECTIONS = 100
DEBUG = True
LOG_LEVEL = "INFO"
