# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 23:01:35 2026

@author: yuu
Mark country that population exceed 1 billion and less than 1 billion
"""

import json
from pygal.maps import world

def getCountryCode(countryName):
    for dictCode, dictName in world.COUNTRIES.items():
        if dictName == countryName:
            return dictCode
    return None

fn = 'populations.json'
with open(fn) as fnObj:
    getDatas = json.load(fnObj)
    
dictData = {}
for getData in getDatas:
    if getData['Year'] == '2000':
        countryName = getData['Country Name']
        countryCode = getCountryCode(countryName)
        population = int(float(getData['Numbers']))
        if countryCode != None:
            dictData[countryCode] = population

dict1, dict2 = {},{}
for code, population in dictData.items():
    if population > 100000000:
        dict1[code] = population
    else:
        dict2[code] = population
        
worldMap = world.World()
worldMap.title = "World Population in 2000"
worldMap.add('Over 100000000',dict1)
worldMap.add('Under 100000000',dict2)
worldMap.render_to_file('Maps/out1_22.svg')

