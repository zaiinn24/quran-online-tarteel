# -*- coding: utf-8 -*-
"""Adds the 31 dua pages written on 7 Dec 2026 (duas_new_a.py and duas_new_b.py) to the Duas & Azkar library."""
from duas_new_a import PAGES_A, ORDER_A
from duas_new_b import PAGES_B, ORDER_B

NEW = ORDER_A + ORDER_B


def apply(PAGES, ORDER):
    for slug in ORDER_A:
        PAGES[slug] = PAGES_A[slug]
    for slug in ORDER_B:
        PAGES[slug] = PAGES_B[slug]
    for slug in NEW:
        if slug not in ORDER:
            ORDER.append(slug)
