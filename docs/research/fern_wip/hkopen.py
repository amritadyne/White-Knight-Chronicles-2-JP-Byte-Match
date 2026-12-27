import sys; sys.path.insert(0,'tools')
from common import load_functions
F=load_functions(); M={}
for l in open('build/c1.log'):
    p=l.split()
    if len(p)>1 and len(p[0])==8: M[int(p[0],16)]=(p[1],' MATCH' in l, p[-1])
import re
print(open('config/symbols.txt').read()[:300] if 0 else '')
import bisect
U=[]
for l in open('config/units.txt'): U.append(l.split())
print(U[:3])
n=0
for a in sorted(F):
    if 0xc80000<=a<0x1000000 and not M.get(a,(0,0,0))[1] and F[a]<=1024: n+=1
print(n)
