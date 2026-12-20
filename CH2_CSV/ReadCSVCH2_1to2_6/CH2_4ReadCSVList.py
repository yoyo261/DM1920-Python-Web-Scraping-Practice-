# -*- coding: utf-8 -*-
"""
Created on Sat Aug  1 23:31:05 2026

@author: yuu
"""

import os
import csv

cwd = os.getcwd()
fn = cwd+'\csvReport.csv'

with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    listReport = list(csvReader)
    
print(listReport[0][1],listReport[0][2])
print(listReport[1][2],listReport[1][5])
print(listReport[2][3],listReport[2][6])