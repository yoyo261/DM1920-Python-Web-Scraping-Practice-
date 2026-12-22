# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 11:28:17 2026

@author: yuu

擷取綱路資料成功
錯誤代碼
錯誤原因
回應表頭
"""
from urllib import request, error
headers = {
    "User-Agent": (
       "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
       "AppleWebKit/537.36 (KHTML, like Gecko) "
       "Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
   )
}

#error 1
url_error = 'http://aaa.24t.com.tw/'
try:
    htmlfile = request.urlopen(url_error)
except error.HTTPError as e:
    print("錯誤代碼",e.code)
    print("錯誤原因",e.reason)
    print("回應表頭",e.headers)
except error.URLError as e:
    print("錯誤原因",e.reason)
else:
    print("擷取綱路資料成功")
print('-'*70)
#error 2
url = 'http://aaa.24ht.com.tw/'
try:
    htmlfile = request.urlopen(url)
except error.HTTPError as e:
    print("錯誤代碼",e.code)
    print("錯誤原因",e.reason)
    print("回應表頭",e.headers)
except error.URLError as e:
    print("錯誤原因",e.reason)
else:
    print("擷取綱路資料成功")
print('-'*70)
#right
url = 'http://aaa.24ht.com.tw/'
try:
    req = request.Request(url,headers=headers)#loaded with header
    htmlfile = request.urlopen(req)
except error.HTTPError as e:
    print("錯誤代碼",e.code)
    print("錯誤原因",e.reason)
    print("回應表頭",e.headers)
except error.URLError as e:
    print("錯誤原因",e.reason)
else:
    print("擷取綱路資料成功")
    