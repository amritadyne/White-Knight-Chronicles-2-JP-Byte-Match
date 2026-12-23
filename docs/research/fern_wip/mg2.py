import importlib
from mab import F
G={}
for n in ('mf1','mg1','md1','md2'):
  F.clear(); m=importlib.import_module(n)
  for k,v in F.items(): G[k]=G.get(k,[])+[(n+x,s) for x,s in v]
F.clear(); F.update({k:v for k,v in G.items() if k not in ('00b5afb8',)})
from mam2 import main
if __name__=='__main__': main()
