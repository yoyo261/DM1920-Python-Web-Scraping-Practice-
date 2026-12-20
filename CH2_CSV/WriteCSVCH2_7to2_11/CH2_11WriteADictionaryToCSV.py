# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 23:08:24 2026

@author: yuu
"""

import csv

dictList = [{'Name':'Hung','Age':35,'City':'Taipei'},{'Name':'James','Age':40,'City':'Chicago'}]

fn = 'out2_11.csv'
with open(fn,'w',newline='') as csvFile:
    field = ['Name','Age','City']
    dictWriter = csv.DictWriter(csvFile,fieldnames=field)
    dictWriter.writeheader()
    for row in dictList:
        dictWriter.writerow(row)