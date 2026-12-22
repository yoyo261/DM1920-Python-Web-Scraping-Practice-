# -*- coding: utf-8 -*-
"""
Created on Wed Sep  2 23:04:24 2026

@author: yuu
"""

import requests

url = 'http://httpbin.org/cookies'
cookies = dict(key1='value1')
r = requests.get(url,cookies=cookies)
print(r.text)

# {
#   "cookies": {
#     "key1": "value1"
#   }
# }