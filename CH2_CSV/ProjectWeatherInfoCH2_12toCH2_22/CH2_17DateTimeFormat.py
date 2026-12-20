# -*- coding: utf-8 -*-
"""
Created on Sat Aug  8 22:36:08 2026

@author: yuu
格式化參數 (strftime / strptime Parameters)
"""

from datetime import datetime

dateOnj = datetime.strptime('2017/1/1','%Y/%m/%d')
print(dateOnj)