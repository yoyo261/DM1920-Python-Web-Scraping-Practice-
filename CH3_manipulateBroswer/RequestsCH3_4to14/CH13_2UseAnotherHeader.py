# -*- coding: utf-8 -*-
"""
Created on Sun Aug 23 20:34:48 2026

@author: yuu
"""

import requests
headers = {
    "User-Agent": (
       "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
       "AppleWebKit/537.36 (KHTML, like Gecko) "
       "Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
   )
}
url = 'https://www.kingstone.com.tw/search/key/python%E6%9C%80%E5%BC%B7%E5%85%A5%E9%96%80%E9%82%81%E5%90%91%E6%95%B8%E6%93%9A%E7%A7%91%E5%AD%B8%E4%B9%8B%E8%B7%AF?'
htmlfile = requests.get(url,headers=headers)
htmlfile.raise_for_status()
print("偽裝瀏覽器擷取綱路資料成功")