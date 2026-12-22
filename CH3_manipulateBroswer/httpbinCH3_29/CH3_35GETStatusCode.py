# -*- coding: utf-8 -*-
"""
Created on Mon Aug 31 23:14:38 2026

@author: yuu
"""

import requests
url = 'https://www.httpbin.org/get'
r = requests.get(url)
print(r.status_code)#200
print(r.reason)#OK