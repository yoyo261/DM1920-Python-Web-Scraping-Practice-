# -*- coding: utf-8 -*-
"""
Created on Fri Aug 21 22:30:10 2026

@author: yuu
Even a right url can block automate request
server always block robot.txt
"""
import requests

url = 'https://www.kingstone.com.tw/basic/2013120735194/?lid=search&actid=WISE'
htmlfile = requests.get(url)
htmlfile.raise_for_status()
