# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 22:50:43 2026

@author: yuu
"""

import requests
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}
url = 'https://www.httpbin.org/post'
form_data = {'gender':'M','page':'1'}
r= requests.post(url,json=form_data,headers=headers)
print(r.url)
print('-'*60)
print('r.request.headers :\n',headers)
print('-'*60)
print('r.headers :\n',r.headers)

# https://www.httpbin.org/post
# ------------------------------------------------------------
# r.request.headers :
#  {'User-Agent': 'Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'}
# ------------------------------------------------------------
# r.headers :
#  {'Date': 'Sun, 30 Aug 2026 14:59:43 GMT', 'Content-Type': 'application/json', 'Content-Length': '620', 'Connection': 'keep-alive', 'Server': 'gunicorn/19.9.0', 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Credentials': 'true'}