# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 12:52:14 2026

@author: yuu
"""

import requests,bs4
url = 'https://www.thsrc.com.tw/'
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
htmlfile = requests.get(url,headers=headers)
objSoup = bs4.BeautifulSoup(htmlfile.text,'lxml')
stations = objSoup.find('select',id='select_location01').find_all('option')
print('高鐵站名與id')
for station in stations:
    if station['value']:
        print(station.text.strip(),' ',station['value'])