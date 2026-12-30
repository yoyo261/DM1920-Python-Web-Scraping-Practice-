# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 13:07:14 2026

@author: yuu
the train time slot must be get from requesting the server, not writen in the website html
html post method
班次
出發
抵達
行車時間
自由座車廂
"""

import requests
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://www.thsrc.com.tw/",
    "Origin": "https://www.thsrc.com.tw",
    "X-Requested-With": "XMLHttpRequest",
}
session = requests.Session()
url = "https://www.thsrc.com.tw/TimeTable/Search"

session.get(url,headers=headers)
form = {
        'SearchType':'S',
        "Lang":"TW",
        'StartStation':'TaiPei',
        'EndStation':'ZuoYing',
        'OutWardSearchDate':'2026/12/29',
        'OutWardSearchTime':'13:30',
        "ReturnSearchDate": "2026/12/30",
        "ReturnSearchTime": "10:00",
        "DiscountType": ""
        }
htmlfile = session.post(url,headers=headers,data=form)

if htmlfile.status_code == 200:
    time_table = htmlfile.json()
else:
    print(f"請求失敗，狀態碼： {htmlfile.status_code}")

col = ['TrainNumber','DepartureTime','DestinationTime','Duration','NonReservedCar']
schedules = [['班次','出發','抵達','行車時間','自由座車廂']]
for t in time_table['data']['DepartureTable']['TrainItem']:
    schedules.append([t[c] for c in col])
for s in schedules:
    print(s)
    

