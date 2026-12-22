# -*- coding: utf-8 -*-
"""
Created on Fri Aug 21 22:19:22 2026

@author: yuu
request run in try...Except loop
下載成功
綱頁下載失敗
程式結束
"""
import requests

url = 'http://www.gzaxxc.com/file_not_existed'
try:
    htmlfile = requests.get(url)
    print("下載成功")
except Exception as err:
    print(f"綱頁下載失敗: {err}")
print("程式結束")
# 綱頁下載失敗: HTTPConnectionPool(host='www.gzaxxc.com', port=80): 
# Max retries exceeded with url: /file_not_existed 
# (Caused by NameResolutionError("<urllib3.connection.HTTPConnection object at 0x0000022E39469DF0>: 
# Failed to resolve 'www.gzaxxc.com' ([Errno 11001] getaddrinfo failed)"))
# 程式結束