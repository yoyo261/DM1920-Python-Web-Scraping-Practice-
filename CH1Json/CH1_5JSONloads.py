# -*- coding: utf-8 -*-
"""
Created on Tue Jul 14 00:11:11 2026

@author: yuu
loads in JSON: turn JSON to python objecy
"""
import json
jsonObj = '{"b":80,"a":25,"c":60}' #JSON must add ''
dictObj = json.loads(jsonObj)
print(dictObj)
print(type(dictObj))