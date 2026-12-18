# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 22:38:18 2026

@author: yuu
1/if json exist, read the file
2/ if the json not exist, take input read var and write to a file
"""

import json
fn = 'login1_13.json'
try:
    with open(fn) as fnObj:
        login = json.load(fnObj)
except Exception:
    login = input("請輸入賬號:")
    with open(fn,'w') as fnObj:
        json.dump(login,fnObj)
        print("系統已經記錄你的帳號")
else:
    print(f"{login}!歡迎回家!")