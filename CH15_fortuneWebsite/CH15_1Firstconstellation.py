# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 22:53:31 2026

@author: yuu
"""

import requests
import bs4
import ssl
class LegacySSL(requests.adapters.HTTPAdapter):
    def init_poolmanager(self, *args, **kwargs):
        ctx = ssl.create_default_context()
        ctx.options |= getattr(ssl, "OP_LEGACY_SERVER_CONNECT", 0x4)
        super().init_poolmanager(*args, ssl_context=ctx, **kwargs)

url = "http://www.xzw.com/fortune/"
s = requests.Session()
s.mount("https://", LegacySSL())
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
htmlfile = s.get(url,headers=headers)
objSoup = bs4.BeautifulSoup(htmlfile.text,'lxml')
constellation = objSoup.find('div',id='list')
print(constellation.h1.text)
con = constellation.find('div','al al1').find('strong')
print(con.text)
dateofbrith = constellation.find('div','al al1').find('small')
print(dateofbrith.text)
# fortune = constellation.find('div','al al1').span
# print(fortune.txt)
txt = constellation.find('div','al al1').find('p')
print(txt.text)