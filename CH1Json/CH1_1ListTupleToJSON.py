# -*- coding: utf-8 -*-
"""
Created on Sat Jul 11 23:52:50 2026

@author: yuu
"""

import json

listNumbers = [5,10,20,1]
tupleNumbers = (1,5,10,9)

jsonData1 = json.dumps(listNumbers)
jsonData2 = json.dumps(tupleNumbers)

print("串列轉換成json的陣列",jsonData1)
print("元組轉換成json的陣列",jsonData2)
print("json陣列在Python的資料類型 ",type(jsonData1))