# -*- coding: utf-8 -*-
"""
Created on Sat Dec 26 11:42:37 2026

@author: yuu
the gif consit of two part
first part, web site:"http://www.xzw.com"
second part, floder: e.g./static/public/images/fortune/image/s_1.gif
搜尋到的圖片數量=
圖片下載成功
"""

import requests,bs4,ssl,os

class LegacySSL(requests.adapters.HTTPAdapter):
    def init_poolmanager(self,*args, **kwargs):
        ctx = ssl.create_default_context()
        ctx.options |= getattr(ssl, "OP_LEGACY_SERVER_CONNECT",0x4)
        super().init_poolmanager(*args, ssl_context=ctx,**kwargs)
        
url = "https://www.xzw.com/fortune/"
s = requests.session()
s.mount("https://",LegacySSL())

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
htmlfile = s.get(url,headers=headers)
objSoup = bs4.BeautifulSoup(htmlfile.text,'lxml')
constellation = objSoup.find('div',id='list')
cons = constellation.find('div','alb').find_all('div')

pict_url = "http://www.xzw.com"
photos = []
for con in cons:
    pict = con.a.img['src']
    photos.append(pict_url+pict)

destDir = 'out15_3'
if os.path.exists(destDir) == False:
    os.mkdir(destDir)

print("搜尋到的圖片數量=",len(photos))
for photo in photos:
    picture = s.get(photo)
    picture.raise_for_status()
    print(f"{photo} 圖片下載成功.")
    pictFIle = open(os.path.join(destDir,os.path.basename(photo)),'wb')
    for diskStorage in picture.iter_content(10240):
        pictFIle.write(diskStorage)
    pictFIle.close()










