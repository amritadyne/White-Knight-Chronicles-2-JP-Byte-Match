# handrun.py: scores the variants of hand.py; exact ones go to build/try/ti/done, the best other one to build/menu/uk
import os, sys,re,itertools; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
def go(a,O):
    with ThreadPoolExecutor(3) as ex: R=sorted(zip(ex.map(lambda o:vary.score(o[1])[0],O),O),key=lambda q:q[0])
    for z,(n,t) in R[:3]: print(a,z,n)
    if R[0][0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(R[0][1][1])
    else: open('build/menu/uk/%s.cpp'%a,'w').write(R[0][1][1])
