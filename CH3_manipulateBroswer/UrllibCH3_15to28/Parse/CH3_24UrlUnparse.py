# -*- coding: utf-8 -*-
"""
Created on Wed Aug 26 22:31:26 2026

@author: yuu
assemble the 6 parts to an url
"""

from urllib import parse
scheme = 'https'
netloc = 'docs.python.org'
path = '/3/search.html'
params = ''
query = 'q=parse'
frament = ''
url_unparse = parse.urlunparse((scheme,netloc,path,params,query,frament))#tuple
print(url_unparse)
url_unparse = parse.urlunparse([scheme,netloc,path,params,query,frament])
print(url_unparse)