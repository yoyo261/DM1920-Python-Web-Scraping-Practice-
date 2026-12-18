# -*- coding: utf-8 -*-
"""
Created on Thu Jul 23 23:16:42 2026

@author: yuu
"""

from pygal.maps import world
for countryCode in sorted(world.COUNTRIES.keys()):
    print("國家代碼:",countryCode,"國家名稱:",world.COUNTRIES[countryCode])


