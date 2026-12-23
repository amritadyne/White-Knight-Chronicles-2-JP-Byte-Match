from h69 import *
W='#include "wkc2.h"\nstruct Q;\n'
T={}
SWP={'m':'u32 t[4]; __builtin_memcpy(t, &x, 16); __builtin_memcpy(&x, &y, 16); __builtin_memcpy(&y, t, 16);','M':'char t[16]; __builtin_memcpy(t, &x, 16); __builtin_memcpy(&x, &y, 16); __builtin_memcpy(&y, t, 16);','r':'R t; __builtin_memcpy(&t, &x, 16); __builtin_memcpy(&x, &y, 16); __builtin_memcpy(&y, &t, 16);','s':'R t = x; x = y; y = t;'}
for (sk,sw),k1,k2,(d,(gd,GG)),st,ptr in itertools.product(SWP.items(),(0,1),(0,1),enumerate([('extern G* M;','M'),('struct SG { G* p; }; extern SG M;','M.p'),('extern u32 M;','((G*)M)')]),('u32 c, d;','u32 c[2];','char c[8];','void* c; int d;'),(0,1)):
  A='a[%s]' if ptr==0 else '(*(R*)(a + (%s) * 16))'
  ld='R* a = GG->list; ' if ptr==0 else 'char* a = (char*)GG->list; '
  c1=(A%'i - 1',A%'i') if k1 else (A%'i',A%'i + 1'); c2=(A%'j',A%'j + 1') if k2 else (A%'j - 1',A%'j')
  bd='{ R& x = %s; R& y = %s; if (x.key >= y.key) { '+sw+' sw = true; } }'
  p1='{ '+ld+('for (int i = lo + 1; i <= hi; i++) ' if k1 else 'for (int i = lo; i < hi; i++) ')+bd%c1+' }'
  p2='{ '+ld+('for (int j = hi - 1; j >= lo; j--) ' if k2 else 'for (int j = hi; j > lo; j--) ')+bd%c2+' }'
  T[f'{sk}{k1}{k2}{d}{ptr}{st}']=(W+'struct R { u32 a; u32 key; '+st+' };\nstruct G { char p[216]; Q* ok; u32 q; int n; R* list; };\n'+gd+'\nextern "C" int fn_00473158() { if (!GG->ok) return 0; if (!GG->list) return 0; if (!GG->n) return 0; int lo = 0; int hi = GG->n - 1; bool sw; do { sw = false; '+p1+' if (!sw) break; hi--; sw = false; '+p2+' lo++; } while (sw); return 1; }\n').replace('GG',GG)
r=sorted(E3(0x473158,T)); print(len(r),[x[2][-300:] for x in r if x[0]>1e8][:1])
seen=set()
for x in r:
    k=x[1][0]+x[1][3:5]
    if k not in seen and x[0]<1e8: seen.add(k); print(x[0],x[1],end=' | ')
sv(0x473158,T,1)
