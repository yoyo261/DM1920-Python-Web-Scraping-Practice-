# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 00:11:42 2026

@author: yuu
"""

import json
objlist = [{"日本":"Japan","首都":"Tokyo"},
                      {"美國":"USA","首都":"Washington"}]
fn = 'out1_9_2.json'
with open(fn,'w',encoding='utf-8') as fnObj:
    json.dump(objlist,fnObj,indent=2,ensure_ascii=False)
    
#ensure_ascii=False for chinese