# -*- coding: utf-8 -*-
"""
Created on Wed Aug 19 23:15:49 2026

@author: yuu
The Python requests module is a third‑party HTTP client library
 that makes sending web requests far easier and more human‑friendly
 than the built‑in urllib tools. It is widely used because of its clean API,
 automatic connection handling, and strong support for modern web standards.

"""

import requests
url = 'http://www.mcut.edu.tw'
htmlfile =requests.get(url)
print(type(htmlfile))#<class 'requests.models.Response'>