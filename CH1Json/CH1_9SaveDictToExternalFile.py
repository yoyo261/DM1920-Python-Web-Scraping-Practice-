# -*- coding: utf-8 -*-
"""
Created on Sun Jul 19 00:19:08 2026

@author: yuu
save a structured dict
into a external .json file
"""
import json
obj = '{"Asia":\
       [{"Japan":"Tokyo"},\
       {"China":"Beijing"}]\
       }'
fn = "out1_9.json"
with open(fn,"w") as fnObj:
    json.dump(obj,fnObj)