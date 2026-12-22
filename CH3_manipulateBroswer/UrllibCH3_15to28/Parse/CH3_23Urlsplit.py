# -*- coding: utf-8 -*-
"""
Created on Wed Aug 26 22:22:56 2026

@author: yuu
"""

from urllib import parse

url = 'https://docs.python.org/3/search.html?q=parse'
urp = parse.urlsplit(url)
print(type(urp))
print(urp)
print('scheme = ',urp.scheme)
print('netloc = ',urp.netloc)
print('path = ',urp.path)
print('query = ',urp.query)
print('fragment = ',urp.fragment)