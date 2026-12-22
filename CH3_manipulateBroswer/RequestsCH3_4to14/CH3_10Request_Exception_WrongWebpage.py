# -*- coding: utf-8 -*-
"""
Created on Fri Aug 21 22:11:04 2026

@author: yuu
下載成功
綱頁下載失敗
程式結束
"""
import requests

url = 'http://www.gzaxxc.com/file_not_existed'#
htmfile = requests.get(url)
try:
    htmfile.raise_for_status()
    print("下載成功")
except Exception as err:
    print(f"綱頁下載失敗: {err}")
print("程式結束")# no error for request handle fake url