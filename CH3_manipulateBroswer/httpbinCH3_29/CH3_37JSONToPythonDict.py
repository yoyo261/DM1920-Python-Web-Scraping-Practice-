# -*- coding: utf-8 -*-
"""
Created on Wed Sep  2 22:56:36 2026

@author: yuu
"""

import requests
url = 'http://www.httpbin.org/response-headers?freeform'

r = requests.get(url)
if r.status_code == 200:
    print(r.headers.get('content-type'))
    print('-'*60)
    print(r.json())
    
# {'Content-Length': '87', 'Content-Type': 'application/json', 'freeform': ''}