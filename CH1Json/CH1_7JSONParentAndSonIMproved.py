# -*- coding: utf-8 -*-
"""
Created on Sun Jul 19 00:08:14 2026

@author: yuu
"""

import json

obj = '{"Asia":\
       [{"Japan":"Tokyo"},\
       {"China":"Beijing"}]\
       }'

json_obj = json.loads(obj)
print(json_obj)
print(json_obj["Asia"])
print(json_obj["Asia"][0])
print(json_obj["Asia"][1])
print(json_obj["Asia"][0]["Japan"])
print(json_obj["Asia"][1]["China"])