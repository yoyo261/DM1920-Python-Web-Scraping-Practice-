# -*- coding: utf-8 -*-
"""
Created on Wed Aug  5 23:18:07 2026

@author: yuu
"""

import os,csv
cwd = os.getcwd()
fn = cwd+'\TaipeiWeatherJan.csv'
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    headerRow = next(csvReader)#read next line
print(headerRow)#['Date', 'HighTemperature', 'MeanTemperature', 'LowTemperature']