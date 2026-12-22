# -*- coding: utf-8 -*-
"""
Created on Mon Aug 24 21:58:30 2026

@author: yuu
"""
from urllib import parse

s = '台積電'
url_code = parse.quote(s)
print("URL編碼:",url_code)
code = parse.unquote(url_code)
print('中文編碼:',code)
