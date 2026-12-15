#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 index.html 是否与仓库记录逐字节一致。

用法：python3 verify.py
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(ROOT, 'index.html')
RECORD = os.path.join(ROOT, 'SHA256.txt')

if not os.path.exists(TARGET):
    print('找不到 index.html')
    sys.exit(2)

want = open(RECORD, encoding='utf-8').readline().split()[0]
got = hashlib.sha256(open(TARGET, 'rb').read()).hexdigest()

print('文件大小 :', os.path.getsize(TARGET), '字节')
print('期望 sha256:', want)
print('实际 sha256:', got)
if got == want:
    print('结果: 与仓库完全一致 ✅')
    sys.exit(0)
print('结果: 文件已被修改 ❌（请重新从仓库原样获取，不要手动修改）')
sys.exit(1)