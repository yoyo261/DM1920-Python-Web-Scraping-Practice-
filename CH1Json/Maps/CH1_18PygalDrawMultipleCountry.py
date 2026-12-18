# -*- coding: utf-8 -*-
"""
Created on Sun Jul 26 21:38:31 2026

@author: yuu
"""

from pygal.maps import world

worldMap = world.World()
worldMap.title = 'China/Japan/Thailand'
worldMap.add('Aisa',['cn','jp','th'])
worldMap.render_to_file('out1_18Mark3COuntry.svg')