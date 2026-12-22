# -*- coding: utf-8 -*-
"""
Created on Wed Aug 26 22:38:51 2026

@author: yuu
"""

from urllib import parse

url_python = 'https://docs.python.org/3/search.html'
query = {
    'q':'parse',
    'check_keywords':'yes',
    'area':'default'}
url = url_python + parse.urlencode(query)#convert dict to an url
print(url)