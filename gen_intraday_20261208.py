#!/usr/bin/env python3
"""
2026年12月08日 盘中快报生成脚本
使用 V3.0 IntradayGenerator 生成
"""
import sys, os, shutil, json
WORK_DIR = '/root/daily-news-insight'
sys.path.insert(0, os.path.join(WORK_DIR, 'v3'))
os.chdir(WORK_DIR)
from generators.intraday import IntradayGenerator
from generators.list_page import ListPageGenerator

date_str = '2026年12月08日'

indices = [
    {'name': '上证指数', 'value': '3,632.99', 'change': '+0.90%', 'up': True, 'icon': 'trending_up'},
    {'name': '深证成指', 'value': '10,783.41', 'change': '+1.74%', 'up': True, 'icon': 'trending_up'},
    {'name': '创业板指', 'value': '2,346.22', 'change': '+1.96%', 'up': True, 'icon': 'trending_up'},
    {'name': '科创50', 'value': '1,369.17', 'change': '+3.07%', 'up': True, 'icon': 'trending_up'},
]
