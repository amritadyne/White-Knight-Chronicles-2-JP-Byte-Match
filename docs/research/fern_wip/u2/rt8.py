from rr3 import *
s=open(S+'/u2/rt2.py').read().split("V={")[0]; exec(s)
import collections
TY={'u32':'j','const u8*':'PKh','const void*':'PKv'}
for a in ('00a2da24','00a2d7e4'):
 V=[]
 for To in TY:
  for Tg in TY:
   for Th in TY:
    for To2 in ('u32 q',):
     for ckp in (0,1,2):
      for sp in (0,1,2):
       c=lambda T,x:'(%s)%s'%(T,x)
       h16='static inline void h16(u8* d, %s s) { __builtin_memcpy(d, (const void*)s, 16); }\n'%Th
       h8='static inline void h8(u8* d, %s s) { u64 v; fn_00a3cfac(&v, (const void*)s); __builtin_memcpy(d, &v, 8); }\n'%Th if a=='00a2d7e4' else 'static inline void h8(u8* d, %s s) { u64 v; __builtin_memcpy(&v, (const void*)s, 8); fn_00a3cf08(d, v); }\n'%Th
       k8='h8(a->d, %s);'%c(Th,'s'); k16='h16(a->d, %s);'%c(Th,'s')
       b=sw(k16,k8,k8+' a->v = p | q << 16;') if a=='00a2d7e4' else sw(k8,k16,k16+' a->v = p | q << 16;')
       if sp==1: b=b.replace('a->v = p | q << 16;','a->v |= q << 16;')
       g='static inline u32 g(Ad* a, u32 t, %s s, u16 p, %s) { %s }\n'%(Tg,'u32 q' if sp<2 else 'u16 q',(CK if ckp==0 else '')+I+b)
       f='u32 f(Ad* a, u32 t, %s s, u16 p, u32 q) { %sreturn g(a, t, %s, p, q); }\n// as ._Z1fP2Adj%stj %s\n'%(To,CK if ckp==1 else 'if (!a || !(u32)s) return 3; ' if ckp==2 else '',c(Tg,'s'),TY[To],a)
       V.append(H+h16+h8+g+f)
 r,D=bat.score(a,V,fl=['-O2']); print(a,collections.Counter(r)); i=min(range(len(V)),key=lambda i:r[i]); print(V[i][-1300:]); bat.show(a,D[i],700)
 if not r[i]: open(S+'/gm/u2_%s.cpp'%a,'w').write(V[i]); print('MATCH')
