# -*- coding: utf-8 -*-
"""
Created on Fri Aug 21 22:38:19 2026

@author: yuu
python program to fool server
pretend to be broswer
add a http header
"""
import requests

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}
url = 'https://www.kingstone.com.tw/'
htmlfile = requests.get(url,headers=headers)
htmlfile.raise_for_status()
print("偽裝瀏覽器擷取綱路資料成功")
