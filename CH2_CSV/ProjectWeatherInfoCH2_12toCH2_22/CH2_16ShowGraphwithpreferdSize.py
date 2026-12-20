# -*- coding: utf-8 -*-
"""
Created on Sun Aug  9 22:36:00 2026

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
        highTemps.append(row[1])
        
plt.figure(dpi=80,figsize=(12,8))
plt.plot(highTemps)
plt.title("Weather Report, Jan. 2017", fontsize=24)
plt.xlabel("", fontsize=14)
plt.ylabel("Temperature (C)",fontsize=14)
plt.tick_params(axis='both',labelsize=12,color='red')
plt.show()