from rf1 import *
import re
print(re.findall(r'struct Rg.*',open(S+'/best/00a73d20.cpp').read()))
for a in ('00a73d20','00a73f04','00a76094'):
  s=open(S+'/best/%s.cpp'%a).read(); t=s.replace(' r.p = p; r.p = p +',' r.p = p +'); V=[]
  H=r'char\* p = \*q; Rg r; r\.n = (\d+);'
  for x in (r'char* p = *q; Rg r = {p, \1};',r'Rg r; r.p = *q; char* p = r.p; r.n = \1;',r'Rg r; r.p = *q; r.n = \1; char* p = r.p;',r'Rg r = {*q, \1}; char* p = r.p;',r'Rg r; char* p = r.p = *q; r.n = \1;',r'char* p = *q; Rg r; ini(r, p, \1);',r'char* p = *q; Rg r(p, \1);',r'char* p = *q; Rg r; *(volatile Rg*)&r = Rg(); '):
    v=re.sub(H,x,t)
    if 'ini(' in x: v=v.replace('void f(','static inline void ini(Rg& r, char* p, u32 n) { r.p = p; r.n = n; }\nvoid f(')
    V.append(v)
  V+=[re.sub(r'r\.p = p \+ (\d+); r\.n = (\d+);',y,v) for v in V for y in (r'r.n = \2; r.p = p + \1;',r'r.p += \1; r.n = \2;')]
  V+=[v.replace('struct Rg {','struct __attribute__((aligned(8))) Rg {') for v in V]
  V=[v.replace('char* p; u32 n;','char* volatile p; volatile u32 n;') for v in V]+[v.replace('char* p; u32 n;','char* p; volatile u32 n;') for v in V]+[re.sub(r'(r\.p = p;|r = \{p, \d+\};)',r'\1 __asm__ volatile ("" : : : "memory");',v) for v in V]
  try2(a,V,500)
