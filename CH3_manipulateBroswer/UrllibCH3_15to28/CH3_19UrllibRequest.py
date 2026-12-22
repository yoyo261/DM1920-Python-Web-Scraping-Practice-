# -*- coding: utf-8 -*-
"""
Created on Mon Aug 24 21:38:07 2026

@author: yuu
"""
import urllib.request
headers = {
    "User-Agent": (
       "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
       "AppleWebKit/537.36 (KHTML, like Gecko) "
       "Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
   )
}

url = 'https://aaa.24ht.com.tw'#HTTPError: HTTP Error 403: Forbidden
req = urllib.request.Request(url,headers=headers)
htmlfile = urllib.request.urlopen(req)
print(htmlfile.read().decode('utf-8'))