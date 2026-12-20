# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 23:02:20 2026

@author: yuu
"""

import os,csv

cwd = os.getcwd()
fn = cwd +'\TaipeiWeatherJan.csv'

with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    headerRow = next(csvReader)
    highTemp,lowTemp = [],[]
    for row in csvReader:
        highTemp.append(row[1])
        lowTemp.append(row[3])
        
print('最高温:',highTemp)
print('最低温:',lowTemp)