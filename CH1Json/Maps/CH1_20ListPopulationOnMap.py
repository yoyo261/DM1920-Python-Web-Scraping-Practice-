# -*- coding: utf-8 -*-
"""
Created on Mon Jul 27 22:47:10 2026

@author: yuu
list population of CHina, Japan and thailand
"""
from pygal.maps import world
worldMap = world.World()
worldMap.title = 'Populations in China/Japan/Thailand'
worldMap.add('Asia',{'cn':126235000,'jp':126870000,'th':63155029})
worldMap.render_to_file('out1_20Population1.svg')
