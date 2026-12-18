# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 22:53:28 2026

@author: yuu
"""

import xmltodict
with open('myxml.xml',encoding='utf-8') as f:
    txt = xmltodict.parse(f.read())

print(txt,'\n')
print(txt["深智數位"],'\n')
print('總經理',txt["深智數位"]['總經理'])
print('編輯部',txt["深智數位"]['編輯部'],'\n')
print(txt["深智數位"]['業務部'],'\n')
print(txt["深智數位"]['業務部']['國外'],'\n')

print('國外業務主管',txt["深智數位"]['業務部']['國外']['@主管'],'\n')
print('國外業務人數',txt["深智數位"]['業務部']['國外']['人數'],'\n')
print('國內業務主管',txt["深智數位"]['業務部']['國內'],'\n')