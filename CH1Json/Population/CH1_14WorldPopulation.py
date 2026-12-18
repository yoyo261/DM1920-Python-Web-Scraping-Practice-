# -*- coding: utf-8 -*-
"""
Created on Wed Jul 22 23:18:53 2026

@author: yuu
"""

import json 

fn ='populations.json'
with open(fn) as fnObj:
    getDatas = json.load(fnObj)
    
for getData in getDatas:
    if getData["Year"] == '2000':
        countryName = getData["Country Name"]
        countryCode = getData["Country Code"]
        population = int(float(getData["Numbers"]))
        print("國家代碼 = ",countryCode,"國家名稱 = ",countryName,"人口數 = ",population )