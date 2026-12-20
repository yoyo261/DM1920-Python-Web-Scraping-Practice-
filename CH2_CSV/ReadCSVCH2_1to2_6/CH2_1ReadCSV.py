# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 23:08:24 2026

@author: yuu
"""

import csv
fn = 'C:/Users/yuu/OneDrive/Desktop/2026/July/PythonWebScrapling/CH2_CSV/csvReport.csv' 
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    listReport = list(csvReader)
print(listReport)