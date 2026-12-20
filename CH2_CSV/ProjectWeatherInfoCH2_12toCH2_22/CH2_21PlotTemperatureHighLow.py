# -*- coding: utf-8 -*-
"""
Created on Sat Aug 15 22:48:04 2026

@author: yuu
"""

import csv
import matplotlib.pyplot as plt
from datetime import datetime

fn = 'TaipeiWeatherJan.csv'
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    headerRow = next(csvReader)# 是一個內建函式，用來取得迭代器（iterator）中的下一個元素
    dates, highTemps, lowTemps = [],[],[]
    for row in csvReader:
        try:
            currentDate = datetime.strptime(row[0],"%Y/%m/%d")
            highTemp = int(row[1])
            lowTemp = int(row[3])
        except Exception:
            print("Missed Value")
        else:
            highTemps.append(highTemp )
            lowTemps.append(lowTemp)
            dates.append(currentDate)
            
fig = plt.figure(dpi=80,figsize=(12,8))
plt.plot(dates,highTemps)
plt.plot(dates,lowTemps)
fig.autofmt_xdate()
plt.title("Weather Report, Jan 2017", fontsize=24)
plt.xlabel("",fontsize=14)
plt.ylabel("Temperatur (C)", fontsize=14)
plt.tick_params(axis='both',labelsize=12,color='red')
plt.show()