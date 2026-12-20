# -*- coding: utf-8 -*-
"""
Created on Sat Aug  8 22:49:20 2026

@author: yuu
"""

import os,csv
import matplotlib.pyplot as plt
from datetime import datetime

# cwd = os.getcwd()
# fn = cwd +'\TaipeiWeatherJan.csv'
fn = 'TaipeiWeatherJan.csv'
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    headerRow = next(csvReader)
    dates, highTemps = [], []
    for row in csvReader:
        highTemps.append(int(row[1]))
        currentDate = datetime.strptime(row[0],'%Y/%m/%d')
        dates.append(currentDate)


plt.figure(dpi=80,figsize=(12,8))
plt.plot(dates,highTemps)
plt.title("Weather Report, Jan. 2017", fontsize=24)
plt.xlabel("",fontsize=14)
plt.ylabel("Temperature(C)", fontsize=14)
plt.tick_params(axis='both',labelsize=12,color='red')
plt.show()