# -*- coding: utf-8 -*-
"""
Created on Wed Sep  2 22:59:58 2026

@author: yuu
"""

import requests

url = 'https://www.httpbin.org/image/jpeg'
r = requests.get(url)
img = r.content

fn = 'out3_38.jpg'
with open(fn,'wb') as fout:
    fout.write(img)