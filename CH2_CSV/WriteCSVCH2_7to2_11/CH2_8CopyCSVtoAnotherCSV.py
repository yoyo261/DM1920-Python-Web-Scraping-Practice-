# -*- coding: utf-8 -*-
"""
Created on Mon Aug  3 23:16:47 2026

@author: yuu
"""

import os,csv
cwd = os.getcwd()
infn = cwd + '/csvReport.csv'
outfn = 'out2_8.csv'
with open(infn) as csvRFile:
    csvReader = csv.reader(csvRFile)
    listReport = list(csvReader)

with open(outfn,'w',newline='') as csvOFile:
    csvWriter = csv.writer(csvOFile)
    for row in listReport:
        csvWriter.writerow(row)