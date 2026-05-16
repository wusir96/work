#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试文件
"""

import unittest

class TestMain(unittest.TestCase):
    def test_example(self):
        """示例测试"""
        self.assertEqual(1 + 1, 2)

if __name__ == "__main__":
    unittest.main()
