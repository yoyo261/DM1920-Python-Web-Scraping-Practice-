# -*- coding: utf-8 -*-
"""
Created on Wed Sep  2 23:14:27 2026

@author: yuu
"""

import requests

proxies = {"https":"https://111.234.125.253:28781"
    }

r = requests.get("https://docs.python.org",proxies=proxies)
if r.status_code == 200:
    print("代理IP使用成功")