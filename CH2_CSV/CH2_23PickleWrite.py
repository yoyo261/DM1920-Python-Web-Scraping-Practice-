# -*- coding: utf-8 -*-
"""
Created on Sun Aug 16 22:32:15 2026

@author: yuu
make file unreadble for humen
but binary
ready for program read
"""

import pickle
game_info = {
    "position_X":"100",
    "position_Y":"200",
    "money":300,
    "pocket":["黃金","鑰匙","小刀"]
    }
fn = "ch2_23.dat"
fn_obj = open(fn,'wb')#binary
pickle.dump(game_info,fn_obj)
fn_obj.close()