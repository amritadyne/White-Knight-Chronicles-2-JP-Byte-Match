import sys,os,itertools
import ne3; from ne3 import *
S0=body(F['00b89f90'][408][1]); S1=body(F['00b89d40'][6][1])
F.clear()
from mam import main
def setinit(s,o):
  i=s.index('inline void init() { ')+len('inline void init() { '); j=s.index('}',i); return s[:i]+o+' '+s[j:]
I1='addr = 0; off = 0; next = 0; size = 0; rc = 0; lo = 0; prev = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0; w48 = 0;'
I2='heap = 0; hi = 0; lo = 0; off = 0; next = 0; size = 0; rc = 0; w16 = 0; w20 = 0; prev = 0; w44 = 0; addr = 0; w48 = 0;'
S1=S1.replace('p->hi = a; b->addr = a; b->next = p->next;','p->hi = a; b->next = p->next; b->addr = a;')
C('00b89d40','P2Hpjj',*[setinit(S1,x) for x in (I1,I2)])
P=[]
k=S0.index('b->init(); ')+len('b->init(); '); hd=setinit(S0,I2); k=hd.index('b->init(); ')+len('b->init(); ')
for o in itertools.permutations(('b->lo = base;','b->hi = base + size;','h->w4 = x;','h->cur = b;','h->first = b;')):
  for v in range(3):
    t=hd[:k]+' '.join(o)+' }'
    if v==1: t=t.replace('void f(Hp*','Bk* f(Hp*').replace('h->first = b; }','h->first = b; return b; }')
    if v==2: t=t.replace('h->first = b;','h->first = h->cur;') if o.index('h->cur = b;')<o.index('h->first = b;') else t.replace('h->cur = b;','h->cur = h->first;')
    P.append(t)
C('00b89f90','P2Hpjjj',*dict.fromkeys(P))
if __name__=='__main__': main()
