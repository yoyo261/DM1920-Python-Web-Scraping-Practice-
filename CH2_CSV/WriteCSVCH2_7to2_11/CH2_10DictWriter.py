# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 23:02:37 2026

@author: yuu
Dictwriter = write dictionary to a csv file
"""
import csv
fn = 'out2_10.csv'
with open(fn,'w',newline='') as csvFile:
    fields = ['Name','Age','City']
    dictWriter = csv.DictWriter(csvFile,fieldnames=fields)
    dictWriter.writeheader()
    dictWriter.writerow({'Name':'Hung','Age':35,'City':'Taipei'})
    dictWriter.writerow({'Name':'James','Age':40,'City':'Chicago'})
