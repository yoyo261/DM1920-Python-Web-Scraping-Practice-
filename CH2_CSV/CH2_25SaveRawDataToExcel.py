# -*- coding: utf-8 -*-
"""
Created on Mon Aug 17 23:11:06 2026

@author: yuu
"""

import xlwt
fn = 'out2_25.xls'
datahead = ['phone','TV','Notebook']
price = ['35000','18000','28000']
wb = xlwt.Workbook()
sh = wb.add_sheet('sheet1',cell_overwrite_ok=True)#work sheet
for i in range(len(datahead)):
    sh.write(0,i,datahead[i])
for j in range(len(price)):
    sh.write(1,j,price[j])

wb.save(fn)