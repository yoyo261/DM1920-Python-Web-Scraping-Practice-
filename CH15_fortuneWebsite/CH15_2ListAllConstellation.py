# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 23:51:37 2026

@author: yuu
"""

import requests,bs4,ssl

class LegacySSL(requests.adapters.HTTPAdapter):
    def init_poolmanager(self,*args,**kwargs):
        ctx = ssl.create_default_context()
        ctx.options |= getattr(ssl,"OP_LEGACY_SERVER_CONNECT",0x4)
        super().init_poolmanager(*args,ssl_context=ctx,**kwargs)

url = "http://www.xzw.com/fortune/"
s = requests.Session()
s.mount("https://",LegacySSL())

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
htmlfile = s.get(url,headers=headers)

objSoup = bs4.BeautifulSoup(htmlfile.text,'lxml')
constellation = objSoup.find('div',id='list')
print(constellation.h1.text)
cons = constellation.find('div','alb').find_all('div')
for con in cons:
    c = con.find('dd').find('strong')
    print(c.text)
    dateofbrith = con.find('dd').find('small')
    print(dateofbrith.text)
    forturn = con.find('dd').find('span')
    print(forturn.text)
    txt = con.find('dd').find('p')
    print(txt.text)