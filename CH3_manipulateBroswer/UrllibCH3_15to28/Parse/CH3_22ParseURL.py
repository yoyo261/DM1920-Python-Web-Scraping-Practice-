# -*- coding: utf-8 -*-
"""
Created on Mon Aug 24 22:12:36 2026

@author: yuu
"""
from urllib import parse
url = 'https://docs.python.org/3/search.html?q=parse'
urp = parse.urlparse(url)
print(type(urp))
print(urp)
#6 parts of an url
print('Scheme = ',urp.scheme)
print('netloc = ',urp.netloc)
print('path = ',urp.path)
print('params = ',urp.params)
print('query = ',urp.query)
print('fragmqnt = ',urp.fragment)
