# -*- coding: utf-8 -*-
"""
Created on Fri Aug 21 22:27:33 2026

@author: yuu
"""

import requests

url = 'http://aaa.24ht.com.tw'
htmlfile = requests.get(url)
htmlfile.raise_for_status()

#HTTPError: 403 Client Error: Forbidden for url: http://aaa.24ht.com.tw/