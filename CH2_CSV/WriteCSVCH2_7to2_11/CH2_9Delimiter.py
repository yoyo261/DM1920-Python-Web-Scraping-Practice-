# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 22:56:06 2026

@author: yuu
Delimiter: what separate between elements
"""
import csv

fn = 'out2_9.csv'
with open(fn,'w',newline='') as csvFile:
    csvWriter = csv.writer(csvFile,delimiter='\t')
    csvWriter.writerow(['Name','Age','City'])
    csvWriter.writerow(['Hung','35','Taipei'])
    csvWriter.writerow(['James','40','Chicago'])