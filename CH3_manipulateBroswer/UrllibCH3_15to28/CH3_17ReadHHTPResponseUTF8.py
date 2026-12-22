# -*- coding: utf-8 -*-
"""
Created on Sun Aug 23 22:40:16 2026

@author: yuu
"""
import urllib.request
url = 'https://www.mcut.edu.tw'
htmlfile = urllib.request.urlopen(url)
print(htmlfile.read().decode('utf-8'))