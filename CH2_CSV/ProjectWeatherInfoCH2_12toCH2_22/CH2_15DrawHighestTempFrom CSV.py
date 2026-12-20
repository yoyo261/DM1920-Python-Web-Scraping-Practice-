# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 23:10:51 2026

@author: yuu
"""

import os,csv
import matplotlib.pyplot as plt

cwd = os.getcwd()
fn = cwd +'\TaipeiWeatherJan.csv'

with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    headerRow = next(csvReader)
    highTemps = []
    for row in csvReader:
        highTemps.append(int(row[1]))
        
plt.plot(highTemps)
plt.title('Weather Report, Jan. 2017',fontsize=24)
plt.xlabel("", fontsize=14)
plt.ylabel("Temperature (C)", fontsize=14)
plt.tick_params(axis='both',labelsize=12,color='red')#axis inteval
plt.show()