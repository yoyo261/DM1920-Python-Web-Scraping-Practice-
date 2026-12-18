# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 00:05:42 2026

@author: yuu
CHinese in hex
"""
import json
objlist = [{"日本":"Japan","首都":"Tokyo"},
                      {"美國":"USA","首都":"Washington"}]

fn = 'out_9_1.json'
with open(fn,'w') as fnObj:
    json.dump(objlist,fnObj)

# [{"\u65e5\u672c": "Japan", "\u9996\u90fd": "Tokyo"}, {"\u7f8e\u570b": "USA", "\u9996\u90fd": "Washington"}]
#CHinese unreable