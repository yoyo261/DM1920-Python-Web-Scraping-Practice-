# -*- coding: utf-8 -*-
"""
Created on Mon Aug 24 21:29:07 2026

@author: yuu
版本
綱址
下載
表頭
"""
import urllib.request

url = 'https://www.mcut.edu.tw'
htmlfile = urllib.request.urlopen(url)
print('版本:',htmlfile.version)
print('綱址:',htmlfile.geturl())
print('下載:',htmlfile.status)
print('表頭:')
for header in htmlfile.getheaders():
    print(header)
    
# 版本: 11
# 綱址: https://www.mcut.edu.tw
# 下載: 200
# 表頭:
# ('Server', 'nginx')
# ('Date', 'Mon, 24 Aug 2026 13:35:42 GMT')
# ('Content-Type', 'text/html; charset=UTF-8')
# ('Transfer-Encoding', 'chunked')
# ('Connection', 'close')
# ('Vary', 'Accept-Encoding')
# ('Set-Cookie', '_counter=25109115; path=/; secure; HttpOnly; SameSite=Lax; Secure; SameSite=Lax')
# ('Expires', 'Mon, 31 Dec 2017 00:00:01 GMT')
# ('Last-Modified', 'Mon, 24 Aug 2026 13:35:42 GMT')
# ('Cache-Control', 'no-store, no-cache, must-revalidate')
# ('Cache-Control', 'post-check=0, pre-check=0')
# ('Pragma', 'no-cache')
# ('X-Frame-Options', 'SAMEORIGIN')
# ('Strict-Transport-Security', 'max-age=16000000;includeSubDomains;preload')