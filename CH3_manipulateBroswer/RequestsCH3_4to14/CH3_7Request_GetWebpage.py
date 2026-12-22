# -*- coding: utf-8 -*-
"""
Created on Thu Aug 20 22:41:22 2026

@author: yuu
"""

import requests

url = 'https://www.mcut.edu.tw'
htmlfile = requests.get(url)
if htmlfile.status_code == requests.codes.ok:
    print("取得綱頁內容成功")
else:
    print("取得綱頁內容失敗")
print(htmlfile.text)