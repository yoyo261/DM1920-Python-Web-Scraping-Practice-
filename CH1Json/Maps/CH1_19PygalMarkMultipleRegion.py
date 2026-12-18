# -*- coding: utf-8 -*-
"""
Created on Sun Jul 26 22:29:02 2026

@author: yuu
"""

from pygal.maps import world

worldMap =world.World()
worldMap.title = 'Asia,Europe,Africa, and NOrth America'
worldMap.add('Asia',['cn','jp','th'])
worldMap.add('Europe',['fr','de','it'])
worldMap.add('Africa',['eg','ug','ng'])
worldMap.add('North America',['ca','us','mx'])
worldMap.render_to_file('out1_19MultiplaeRegion.svg')