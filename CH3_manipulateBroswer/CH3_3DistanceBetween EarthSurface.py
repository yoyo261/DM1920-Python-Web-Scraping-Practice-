# -*- coding: utf-8 -*-
"""
Created on Wed Aug 19 23:08:55 2026

@author: yuu
 cos(d/R)=sin(x1)*sin(x2)+cos(x1)*cos(x2)*cos(y1-y2)
"""

import math
r = 6371 #earth radius,ask Eratosthenes
x1, y1 = 22.2838,114.1731 #hong hom grid
x2, y2 = 25.0452, 121.5168#taipei station grid

d = 6371*math.acos(math.sin(math.radians(x1))*math.sin(math.radians(x2))+math.cos(math.radians(x1))*math.cos(math.radians(x2))*math.cos(math.radians(y1-y2)))
print("distance = ",d)
