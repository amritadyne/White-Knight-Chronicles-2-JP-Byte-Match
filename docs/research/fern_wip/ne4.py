import sys,os,itertools,re
import ne3; from ne3 import *
from hc import hc
s=body(F['00b89d40'][6][1]); s=s.replace('#include "wkc2.h"\n','')
s=s.replace('p->hi = a; b->addr = a; b->next = p->next;','p->hi = a; b->next = p->next; b->addr = a;')
i=s.index('inline void init() { ')+len('inline void init() { '); j=s.index('}',i)
I=[x.strip()+';' for x in s[i:j].split(';') if x.strip()]
print(hc('00b89d40','._Z1fP2Hpjj',s[:i]+'@@ '+s[j:],I,14))
s2=body(F['00b89f90'][408][1]).replace('#include "wkc2.h"\n','')
k=s2.index('b->init(); ')+len('b->init(); '); e=s2.index('}',k)
O=[x.strip()+';' for x in s2[k:e].split(';') if x.strip()]
i2=s2.index('inline void init() { ')+len('inline void init() { '); j2=s2.index('}',i2)
I2=[x.strip()+';' for x in s2[i2:j2].split(';') if x.strip()]
# init as macro inside the function: names become b->
t=s2[:k-len('b->init(); ')]+'@@ '+s2[e:]
st=['b->'+x for x in I2]+O
pos=lambda o:max(o.index('b->'+x) for x in I2)<min(o.index(y) for y in O)
print(hc('00b89f90','._Z1fP2Hpjjj',t,st,14))
