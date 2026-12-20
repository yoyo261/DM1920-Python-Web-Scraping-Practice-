# -*- coding: utf-8 -*-
"""
Created on Fri Aug 14 22:35:48 2026

@author: yuu
"""

import csv
import matplotlib.pyplot as plt
from datetime import datetime

fn = 'TaipeiWeatherJan.csv'
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    headerRow = next(csvReader)
    dates, highTemps = [],[]
    for row in csvReader:
        highTemps.append(int(row[1]))
        currentDate = datetime.strptime(row[0],"%Y/%m/%d")
        dates.append(currentDate)
        
fig = plt.figure(dpi=80,figsize=(12,8))
plt.plot(dates,highTemps)
fig.autofmt_xdate(rotation=60)
plt.show()