# -*- coding: utf-8 -*-
"""
Created on Fri Jul 31 23:08:51 2026

@author: yuu
"""

import csv
import os

cwd = os.getcwd()
fn = cwd+'\csvReport.csv'
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    for row in csvReader:
        print(f"Row {csvReader.line_num} = {row}")