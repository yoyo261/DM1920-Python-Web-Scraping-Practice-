# -*- coding: utf-8 -*-
"""
Created on Sun Aug 23 22:35:05 2026

@author: yuu
"""

import urllib.request

url = 'https://www.mcut.edu.tw'
htmfile = urllib.request.urlopen(url)
print(htmfile.read())