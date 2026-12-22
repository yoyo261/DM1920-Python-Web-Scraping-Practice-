# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 22:26:53 2026

@author: yuu
"""

import requests,json

url = 'https://www.httpbin.org'
form_data = {'gender':'M','page':'1'}
r = requests.post(url,json=form_data)
print(r.url)
print('-'*60)
print(r.text)

# https://www.httpbin.org/
# ------------------------------------------------------------
# <!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 3.2 Final//EN">
# <title>405 Method Not Allowed</title>
# <h1>Method Not Allowed</h1>
# <p>The method is not allowed for the requested URL.</p>