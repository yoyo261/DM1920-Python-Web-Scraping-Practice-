# -*- coding: utf-8 -*-
"""
Created on Fri Aug 28 22:51:46 2026

@author: yuu
錯誤原因
擷取綱路資料成功

"""
from urllib import request,error
headers = {
    "User-Agent": (
       "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
       "AppleWebKit/537.36 (KHTML, like Gecko) "
       "Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
   )
}
url_error = 'http://aaa.24t.com.tw/'
try:
    htmlfile = request.urlopen(url_error)
except error.URLError as e:
    print("錯誤原因:",e.reason)
else:
    print("擷取綱路資料成功")
#right
url = 'http://aaa.24ht.com.tw/'
try:
    req = request.Request(url,headers=headers)
    htmlfile = request.urlopen(req)
except error.URLError as e:
    print("錯誤原因:",e.reason)
else:
    print("擷取綱路資料成功")

# Reloaded modules: torch.ops, torch.classes
# 錯誤原因: [Errno 11001] getaddrinfo failed
# 錯誤原因: Forbidden