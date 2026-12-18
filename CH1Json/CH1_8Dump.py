# -*- coding: utf-8 -*-
"""
Created on Sun Jul 19 00:15:16 2026

@author: yuu
dump() canconvert python data to json file
a source file .json
"""

import json
dictObj ={'b':80,'a':25,'c':60}
fn = 'out1_8.json'
with open(fn,"w") as fnObj:
    json.dump(dictObj,fnObj)

