# -*- coding: utf-8 -*-
"""
Created on Fri Aug 28 22:47:38 2026

@author: yuu
"""

from urllib import parse

query_str = 'q=parse&check_keywords=yes&area=default'
print('parse.parse_qs = ',parse.parse_qs(query_str))#dict
print('parse.parse_qsl = ',parse.parse_qsl(query_str))#to list

# parse.parse_qs =  {'q': ['parse'], 'check_keywords': ['yes'], 'area': ['default']}
# parse.parse_qsl =  [('q', 'parse'), ('check_keywords', 'yes'), ('area', 'default')]