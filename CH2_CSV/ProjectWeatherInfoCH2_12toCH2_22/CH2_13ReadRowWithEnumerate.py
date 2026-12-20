# -*- coding: utf-8 -*-
"""
Created on Wed Aug  5 23:23:58 2026

@author: yuu
"""

import os,csv

cwd = os.getcwd()
fn = cwd +'\TaipeiWeatherJan.csv'
with open(fn) as f:
    csvReader = csv.reader(f)
    headerrow = next(csvReader)
for i,header in enumerate(headerrow):
    print(i,header)