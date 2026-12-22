# -*- coding: utf-8 -*-
"""
Created on Thu Aug 20 23:01:49 2026

@author: yuu
"""

import requests

url = 'https://www.mcut.edu.tw/file_not_existed' #content supposed not to exist
htmlfile =requests.get(url)

try:
    htmlfile.raise_for_status()
    print("下載成功")
except Exception as err:
    print(f"綱頁下載失敗{err}")
print("程式結束")
# 404 Client Error: Not Found for url: https://www.mcut.edu.tw/file_not_existed