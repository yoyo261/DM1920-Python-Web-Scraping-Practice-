# -*- coding: utf-8 -*-
"""
Created on Sat Aug  1 23:35:38 2026

@author: yuu
"""

import os
import csv

cwd = os.getcwd()
fn = cwd+'\csvPeople.csv'
with open(fn) as csvFile:
    csvDictReader = csv.DictReader(csvFile)#Read dict in csv file
    for row in csvDictReader:
        print(row)