#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具函数模块
"""

def format_string(text):
    """格式化字符串"""
    return text.strip().lower()

def validate_input(data):
    """验证输入数据"""
    if not data:
        return False
    return True

def encrypt_data(data):
    """B3分支新增：加密数据"""
    return f"encrypted_{data}"
