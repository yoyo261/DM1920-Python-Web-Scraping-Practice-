# -*- coding: utf-8 -*-
"""
Created on Sun Aug 23 22:32:38 2026

@author: yuu
"""

import urllib.request

url = 'https://www.mcut.edu.tw'
htmlfile = urllib.request.urlopen(url)#HHTPResponse
print(type(htmlfile))
print(htmlfile)#return object