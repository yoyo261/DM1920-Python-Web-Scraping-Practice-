# -*- coding: utf-8 -*-
"""
Created on Wed Aug 19 23:22:39 2026

@author: yuu
"""

import requests
url = 'https://www.mcut.edu.tw'
htmfile = requests.get(url)
if htmfile.status_code == requests.codes.ok:
    print("取得綱頁內容成功")
else:
    print("取得綱頁內容失敗")