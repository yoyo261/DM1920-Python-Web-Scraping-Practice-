# -*- coding: utf-8 -*-
"""
Created on Thu Aug 20 22:32:06 2026

@author: yuu
取得綱頁內容成功
綱頁內容大小
取得綱頁內容失敗
"""
import requests
url = "https://www.mcut.edu.tw"
htmlfile = requests.get(url)
if htmlfile.status_code == requests.codes.ok:
    print("取得綱頁內容成功")
    print("綱頁內容大小=",len(htmlfile.text))
else:
    print("取得綱頁內容失敗")