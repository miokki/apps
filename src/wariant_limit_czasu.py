"""Analiza wrażliwości: wariant bazowy ograniczony do budżetu czasu (A-29).
Użycie: python -I src/wariant_limit_czasu.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model_finansowy as M

def summary(sc):
    r = M.simulate(sc)
    tot = lambda i: sum(x[i] for x in r)
    hrs = tot(21)
    return dict(shorts=tot(3), long=tot(6), subs=r[-1][8], hours=r[-1][9], ypp=sum(x[10] for x in r),
                rev=tot(16), cost=tot(17), net=tot(18), h=hrs, hpw=hrs / 52, rev_h=tot(16) / hrs)

base = M.scenario_dicts()[1]
lim = dict(base, spw=1, long_pm=0.5, h_adm=2)
for name, sc in [("bazowy", base), ("bazowy, limit czasu (1 Short/tydz., 1 long/2 mies., admin 2 h/mies.)", lim)]:
    s = summary(sc)
    print(name + ": " + ", ".join(f"{k}={v:,.2f}" for k, v in s.items()))
