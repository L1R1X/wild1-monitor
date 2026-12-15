# -*- coding: utf-8 -*-
"""Wild1: только лимитки"""
import re
KW = ["限定", "オリカラ", "別注", "1091", "HERO'S", "限定カラー"]
PAT = re.compile("|".join(map(re.escape, KW)))
def is_wanted(item):
    name = item.get("name") or item.get("title") or ""
    return bool(PAT.search(name))
