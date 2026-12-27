from lv11 import *
import itertools
T={}
b=H.source(o,events(0xdeaac8),0,{}); 
decl={'v':'extern const void* %s;','c':'extern const void* const %s;','i':'extern const int* const %s;','s':'static const void* %s; void set_%s(const void* p) { %s = p; }','st':'struct S_%s { const void* p; }; extern const S_%s %s;','ar':'extern const void* %s[];','w':'extern const void* %s __attribute__((weak));','u':'extern u32 %s;'}
use={'st':'%s.p','ar':'%s[0]','u':'(const void*)%s'}
for x,y in itertools.product(decl,decl):
  for sw in (0,1):
    t=b
    for g,k in (('g_1433d14',x),('g_1433d24',y)):
        t=t.replace(', %s,'%g,', '+use.get(k,'%s')%g+',').replace('extern const void* %s;'%g,decl[k].replace('%s',g))
    if sw: L=t.split('\n'); i=[n for n,l in enumerate(L) if 'g_1433d14' in l and 'hkMember' not in l][0]; L[i],L[i+1]=L[i+1],L[i]; t='\n'.join(L)
    T['00deaac8',x,y,sw]=t
r=score(T); print([(x[0],)+x[1][1:] for x in r[:8]]); print([x[2][:200] for x in r if x[0]<0][:2]); keep(T,r)
