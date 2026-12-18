# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 22:23:12 2026

@author: yuu
"""

import json

fn = 'login.json'
login = input("請輸入賬號:")
with open(fn,'w') as fnObj:
    json.dump(login,fnObj)
    print("%s!歡迎使用本系統!"%login)#output the login name into an independent json file