import pz3
from pz3 import *
o1['V']=['const char* q = s; char* p = d; char* e = d + 256;','char* p = d; char* e = d + 256; const char* q = s;','const char* q = s; char* p = d; char* e = p + 256;','char* p = d; const char* q = s; char* const e = d + 256;']
o1['LP']=[x.replace('const char* q = s; ','').replace('*s++)','*q++)').replace('c = *s','c = *q').replace(' s++',' q++').replace('@DQ','@D').replace('@D','@DQ') for x in o1['LP']]
D0=[o1['D'][i] for i in range(len(o1['D']))]; D=[]
for d in D0:
  for u in ('s += 2; @UP','@UP s += 2;','const char* w = s + 2; if (p == d) return false; s = w; @UQ','if (p == d) return false; s += 2; @UQ'):
    D.append(d.replace('s += 2; @UP',u))
o1['D']=D
def g4(c):
    c=dict(c); 
    u=c['UP']; c['D']=c['D'].replace('@UQ',re.sub(r'^if \((p == d|d == p|!rt\(d, p\))\) return false;','',u) if 'rt' not in u else "while (--p > d && *p != '/') ;")
    return g3(c)
if __name__=='__main__': desc(a,o1,g4,100)
