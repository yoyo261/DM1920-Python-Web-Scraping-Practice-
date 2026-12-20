# -*- coding: utf-8 -*-
"""
Created on Mon Aug 17 23:09:11 2026

@author: yuu
"""
import pickle
fn = 'ch2_23.dat'
fn_obj = open(fn,'rb')#read binary
game_info = pickle.load(fn_obj)
fn_obj.close()
print(game_info)