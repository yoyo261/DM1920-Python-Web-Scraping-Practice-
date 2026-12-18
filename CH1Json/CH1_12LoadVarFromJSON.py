# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 22:31:16 2026

@author: yuu
"""

import json
fn = 'login.json'
with open(fn,'r') as fnObj:
    login = json.load(fnObj)
    print(f"{login}!歡迎使用本系統!")