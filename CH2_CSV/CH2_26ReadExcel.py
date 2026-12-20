# -*- coding: utf-8 -*-
"""
Created on Tue Aug 18 22:35:07 2026

@author: yuu
"""
import xlrd
fn = 'out2_25.xls'
wb = xlrd.open_workbook(fn)
sh = wb.sheets()[0]
rows = sh.nrows
for row in range(rows):
    print(sh.row_values(row))
