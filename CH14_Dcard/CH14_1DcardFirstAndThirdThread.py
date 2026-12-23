# -*- coding: utf-8 -*-
"""
Created on Tue Dec 22 23:31:07 2026

@author: yuu
"""

import bs4
from curl_cffi import requests
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}
url = 'https://www.dcard.tw/f'
htmlfile = requests.get(url,headers=headers)
objSoup = bs4.BeautifulSoup(htmlfile.text,'lxml')
print(objSoup.text)
