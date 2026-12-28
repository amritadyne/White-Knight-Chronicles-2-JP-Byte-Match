import sys,os;S=os.environ['S'];sys.argv=['x','1','1']
from vax import *
import re
s=open(S+'/ibase.cpp').read(); T=bat.target('00c38a88')
UF=re.search(r'  GV_AI static void ufilln\(.*?\n',s)[0]; DE=re.search(r'  GV_AI static void destroy\(.*?\n',s)[0]; UC=re.search(r'  GV_AI static T\* ucopy\(.*?\n',s)[0]
print(UF,DE,UC)
s=s.replace(DE,DE+'  GV_AI static void destroyx(T* a, T* b) { for (; a != b; ++a) a->~T(); }\n').replace('destroy(base(w) + n, l + n);','destroyx(base(w) + n, l + n);').replace('destroy(w.p + n, l + n);','destroyx(w.p + n, l + n);')
LP=['for (; %s != %s; ++%s) destroy1(%s);','for (; %s != %s; ++%s) %s->~T();','for (const T* q = %s; q != %s; ++q) destroy1(q);','for (T* q = %s; q != %s; ++q) q->~T();','while (%s != %s) destroy1(%s++);','while (%s != %s) %s++->~T();','destroy(%s, %s);','destroyx(%s, %s);']
def lp(i,a,b): n=LP[i].count('%s'); return LP[i]%((a,b,a,a)[:n])
HD=['T* a = p; try { for (; 0 < n; --n, ++a) construct(a, v); }','T* a = p; try { while (0 < n) { construct(a, v); --n; ++a; } }','T* a = p; try { for (; n != 0; --n) { construct(a, v); ++a; } }','T* a = p; try { for (; 0 < n; --n) construct(a++, v); }']
HA=['T* nx = a; try { for (; 0 < n; --n, ++a) construct(a, v); }']
def ufv(h,l): 
    if h<4: return '  GV_AI static void ufilln(T* p, u32 n, const T& v) { %s catch (...) { %s throw; } }\n'%(HD[h],lp(l,'p','a'))
    return '  GV_AI static void ufilln(T* a, u32 n, const T& v) { %s catch (...) { %s throw; } }\n'%(HA[0],lp(l,'nx','a'))
UCH=UC[:UC.index('catch')]
def ucv(l): return UCH+'catch (...) { %s throw; } return d; }\n'%lp(l,'nx','d')
print(ucv(0))
V={}
for h in range(5):
  for l in range(8):
    for u in (None,0,1,2,3,7):
        V[h,l,u]=s.replace(UF,ufv(h,l)).replace(UC,UC if u is None else ucv(u))
def f(t):
    i,(n,z)=t; r=compf('8insert_nE',i,z,['-O2']); return (bat.sc(T,r[1]),n,len(r[1]),sum(a!=b for a,b in zip(T,r[1])),z) if r!='x' else (9999,n)
R=ThreadPool(4).map(f,list(enumerate(V.items()))); R.sort(key=lambda x:x[0]); print([x[:4] for x in R[:6]]); print(ERR[:1]); open(S+'/i2.cpp','w').write(R[0][4])
