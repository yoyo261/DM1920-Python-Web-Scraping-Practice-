# -*- coding: utf-8 -*-
"""
Created on Wed Sep  2 23:08:32 2026

@author: yuu
www.freeproxylists.net/zh
"""
import requests

proxies = {
    "https":"https://111.201.81.189:1080"#ip:port
    }

r = requests.get("https://docs.python.org",proxies=proxies)
