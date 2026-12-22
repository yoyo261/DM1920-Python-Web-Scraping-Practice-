# -*- coding: utf-8 -*-
"""
Created on Mon Aug 24 21:49:15 2026

@author: yuu
"""
import urllib.request
url_pict = 'https://www.baidu.com/img/bd_logo1.png'
fn = 'baidu.png'
pict = urllib.request.urlretrieve(url_pict,fn)