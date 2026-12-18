# -*- coding: utf-8 -*-
"""
Created on Sun Jul 12 23:04:06 2026

@author: yuu
dumps in JSON: turn python data to json object
"""
import json
listObj = [{"Name":"Peter","Age":25,"Gender":"M"}]
jsonData = json.dumps(listObj)

print("串列轉換成json的陣列",jsonData)
print("json陣列在Python的資料類型 ",type(jsonData))