#!/usr/bin/env python3
"""轮盘追号计算: python3 roulette_calc.py 单号 本金 起注"""
import sys
kind, bankroll, base = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
cover = 1 if kind == "单号" else 3
p = cover / 37
spent, stake, spins = 0, base, 0
while spent + stake <= bankroll:
    spent += stake; spins += 1
    if spins % 18 == 0: stake *= 2
print(f"{kind} 本金{bankroll} 起注{base}: 可追{spins}把, 花费{spent}, 至少中一次概率{1-(1-p)**spins:.1%}, 每把真实概率{p:.2%}")
