# -*- coding: utf-8 -*-
"""
Created on Mon Jul 27 22:57:55 2026

@author: yuu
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
    
dictData ={}
for getData in getDatas:
    if getData['Year'] == '2000':
        countryName = getData['Country Name']
        countryCode = getCountryCode(countryName)
        population = int(float(getData["Numbers"]))
        if countryCode != None:
            dictData[countryCode] = population
            
worldMap = world.World()
worldMap.title = 'World Population in 2000'
worldMap.add('Year 2000',dictData)
worldMap.render_to_file('Maps/out1_21WorldPopulation.svg')