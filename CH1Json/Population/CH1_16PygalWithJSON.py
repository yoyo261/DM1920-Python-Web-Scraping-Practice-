# -*- coding: utf-8 -*-
"""
Created on Sat Jul 25 23:28:00 2026

@author: yuu
"""

import json
from pygal.maps import world
def getCountryCode(countryName):
    for dictCode, dictName in world.COUNTRIES.items():
        if dictName == countryName:
            return dictCode
    return None

fn = 'populations.json'
with open(fn) as fnObj:
    getDatas = json.load(fnObj)
    
for getData in getDatas:
    if getData['Year'] == '2000':
        countryName = getData['Country Name']
        countryCode = getCountryCode(countryName)
        populations = int(float(getData['Numbers']))
        if countryCode != None:
            print(countryCode,"/",countryName,":",populations)
        else:
            print(countryName,"名稱不吻合")