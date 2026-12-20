# -*- coding: utf-8 -*-
"""
Created on Sat Aug  1 23:27:29 2026

@author: yuu
"""

import os
import csv

cwd = os.getcwd()
fn = cwd+'\csvReport.csv'

with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    listReport = list(csvReader)
for row in listReport:
    print(row)