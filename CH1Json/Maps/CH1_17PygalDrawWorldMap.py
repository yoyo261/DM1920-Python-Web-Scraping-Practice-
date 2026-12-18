# -*- coding: utf-8 -*-
"""
Created on Sun Jul 26 21:27:26 2026

@author: yuu
"""

from pygal.maps import world

worldMap = world.World()
worldMap.title = 'China in the Map'
worldMap.add('China',['cn'])
worldMap.render_to_file('out_17.svg')