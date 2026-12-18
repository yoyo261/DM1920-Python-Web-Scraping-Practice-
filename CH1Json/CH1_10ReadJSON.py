# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 11:41:42 2026

@author: yuu
read out1_9.json
"""
import json
fn = "out1_9.json"
with open(fn,'r') as fnObj:
    data = json.load(fnObj)
    
print(data)
print(type(data))

