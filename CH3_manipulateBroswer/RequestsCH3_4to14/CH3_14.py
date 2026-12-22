# -*- coding: utf-8 -*-
"""
Created on Sun Aug 23 20:52:38 2026

@author: yuu
下載成功
綱頁下載失敗
以儲存綱頁HTML檔案成功
"""
import requests
url = 'https://deepmind.com.tw'
try:
    htmlfile = requests.get(url)
    print("下載成功")
except Exception as err:
    print(f"綱頁下載失敗:{err}")

fn='out3_14.txt'
with open(fn,'wb') as file_Obj:
    for diskStorage in htmlfile.iter_content(40960):
        size = file_Obj.write(diskStorage)
        print(size)
    print(f"以 {fn} 儲存綱頁HTML檔案成功")