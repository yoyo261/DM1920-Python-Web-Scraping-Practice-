# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 21:05:46 2026

@author: yuu
"""

import requests
url = 'https://httpbin.org/get'
form_data = {'gender':'M','page':'1'}
r = requests.get(url,params=form_data)
print(r.url)
#https://httpbin.org/get?gender=M&page=1