#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API接口模块
"""

class API:
    def __init__(self):
        self.base_url = "http://localhost:8000"
    
    def get_data(self, endpoint):
        """获取数据"""
        url = f"{self.base_url}/{endpoint}"
        return {"status": "success", "url": url}
    
    def post_data(self, endpoint, data):
        """提交数据"""
        return {"status": "success", "data": data}
