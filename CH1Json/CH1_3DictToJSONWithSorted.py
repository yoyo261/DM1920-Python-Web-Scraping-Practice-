# -*- coding: utf-8 -*-
"""
Created on Sun Jul 12 23:08:31 2026

@author: yuu
sort_keys parameter in dumps
"""
import json
players = {'Stephen Curry':'GoldenState Warriors',
              'Kevin Durant':'GoldenState Warriors',
              'Lebron James':'Cleveland Cavaliers',
              'James Harden':'Houston Rocket',
              'Paul Gasol':'San Antonio Spurs'}

jsonObj1 = json.dumps(players)
jsonObj2 = json.dumps(players,sort_keys=True)

print("未用排序將字典轉換成json的陣列",jsonObj1)
print("使用排序將字典轉換成json的陣列",jsonObj2)
print("有排序與未用排序物件是否相同 ",jsonObj1==jsonObj2)
print("json陣列在Python的資料類型 ",type(jsonObj1))