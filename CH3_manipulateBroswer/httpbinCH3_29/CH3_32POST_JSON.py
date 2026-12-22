# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 22:19:28 2026

@author: yuu
"""

import requests,json

url = 'http://www.httpbin.org/post'
form_data = {'gender':'M','page':'1'}
r = requests.post(url,data=json.dumps(form_data))
print(r.url)
print('-'*60)
print(r.text)

# {
#   "args": {}, 
#   "data": "{\"gender\": \"M\", \"page\": \"1\"}", 
#   "files": {}, 
#   "form": {}, 
#   "headers": {
#     "Accept": "*/*", 
#     "Accept-Encoding": "gzip, deflate, br, zstd", 
#     "Content-Length": "28", 
#     "Host": "www.httpbin.org", 
#     "User-Agent": "python-requests/2.32.3", 
#     "X-Amzn-Trace-Id": "Root=1-6a943d7c-45a62fcb1bff9d9523ab2914"
#   }, 
#   "json": {
#     "gender": "M", 
#     "page": "1"
#   }, 
#   "origin": "219.73.7.193", 
#   "url": "http://www.httpbin.org/post"
# }