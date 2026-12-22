# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 21:10:51 2026

@author: yuu
"""

import requests

url = 'https://www.httpbin.org/post'
form_data = {'gender':'M','page':'1'}
r = requests.post(url, data=form_data)
print(r.url)
print('-'*60)
print(r.text)

# https://www.httpbin.org/post
# ------------------------------------------------------------
# {
#   "args": {}, 
#   "data": "", 
#   "files": {}, 
#   "form": {
#     "gender": "M", 
#     "page": "1"
#   }, 
#   "headers": {
#     "Accept": "*/*", 
#     "Accept-Encoding": "gzip, deflate, br, zstd", 
#     "Content-Length": "15", 
#     "Content-Type": "application/x-www-form-urlencoded", 
#     "Host": "www.httpbin.org", 
#     "User-Agent": "python-requests/2.32.3", 
#     "X-Amzn-Trace-Id": "Root=1-6a943068-6722523717b1845d1f74cbaa"
#   }, 
#   "json": null, 
#   "origin": "219.73.7.193", 
#   "url": "https://www.httpbin.org/post"
# }