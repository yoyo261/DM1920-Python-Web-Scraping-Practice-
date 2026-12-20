# -*- coding: utf-8 -*-
"""
Created on Mon Aug  3 23:10:09 2026

@author: yuu
"""

import csv
fn = 'out2_7.csv'
with open(fn,'w',newline='') as csvFile:
    csvWriter = csv.writer(csvFile)
    csvWriter.writerow(['Name','Age','City'])
    csvWriter.writerow(['Hung','35','Taipei'])
    csvWriter.writerow(['James','40','Chicago'])