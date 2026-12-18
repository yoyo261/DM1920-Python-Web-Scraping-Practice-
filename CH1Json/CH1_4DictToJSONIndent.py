# -*- coding: utf-8 -*-
"""
Created on Tue Jul 14 00:08:30 2026

@author: yuu
indent: parameter in sorted
"""
import json
players = {'Stephen Curry':'GoldenState Warriors',
              'Kevin Durant':'GoldenState Warriors',
              'Lebron James':'Cleveland Cavaliers',
              'James Harden':'Houston Rocket',
              'Paul Gasol':'San Antonio Spurs'}
jsonObj = json.dumps(players,sort_keys=True,indent=4)
print(jsonObj)