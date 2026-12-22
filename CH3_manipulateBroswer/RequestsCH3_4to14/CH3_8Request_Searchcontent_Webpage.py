# -*- coding: utf-8 -*-
"""
Created on Thu Aug 20 22:48:29 2026

@author: yuu
請輸入欲搜尋的字串
搜尋成功
搜尋失敗
出現 次
出現0次
綱頁下載失敗
"""

import requests
import re #regular expression

url = "https://www.mcut.edu.tw"
htmlfile = requests.get(url)
if htmlfile.status_code == requests.codes.ok:
    pattern = input("請輸入欲搜尋的字串:")
    if pattern in htmlfile.text:
        print(f"搜尋 {pattern} 成功")
    else:
        print(f"搜尋 {pattern} 失敗")
    #method 2: store result in list, then print the list
    name = re.findall(pattern, htmlfile.text)
    if name != None:
        print(f"{pattern} 出現{len(name)}次")
    else:
        print(f"{pattern} 出現0次")
else:
    print("綱頁下載失敗")