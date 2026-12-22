# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 20:49:21 2026

@author: yuu
"""

import requests

url = 'https://www.httpbin.org/get'
r = requests.get(url)
print(r.url)#https://www.httpbin.org/get