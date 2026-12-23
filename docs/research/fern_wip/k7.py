import k6; from k6 import *
import re
o=dict(F); F.clear()
R0='b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e;'
CT=[]
for g in ('(d->a & 32) ? 1 : 2','((d->a & 32) == 0) + 1','!(d->a & 32) + 1'):
  for i,(c1,c2) in enumerate((('Sm(u8 kk, u8 gg, D* d) : z(0), k(kk), g(gg) { %s }'%R0,'Sm s(fn_00b7798c(d->a & 159), %s, d);'%g),('Sm(u8 kk, u8 gg, D* d) { k = kk; g = gg; %s z = 0; }'%R0,'Sm s(fn_00b7798c(d->a & 159), %s, d);'%g),('Sm(D* d, u8 kk) { u8 gg = %s; k = kk; g = gg; %s z = 0; }'%(g,R0),'Sm s(d, fn_00b7798c(d->a & 159));'),
     ('Sm(u8 kk, const D& r) { const D* d = &r; k = kk; g = %s; %s z = 0; }'%(g,R0),'Sm s(fn_00b7798c(d->a & 159), *d);'),
     ('Sm(u8 kk, u8 q, D* d) { k = kk; g = ((q & 32) == 0) + 1; %s z = 0; }'%R0,'Sm s(fn_00b7798c(d->a & 159), d->a, d);'),
     ('Sm() { z = 0; } void st(u8 kk, u8 gg, D* d) { k = kk; g = gg; %s }'%R0,'u8 k = fn_00b7798c(d->a & 159); Sm s; s.st(k, %s, d);'%g))):
    CT.append((c1,'D* d = fn_00b63400(p); '+c2))
for ct,mk in CT:
        a='static inline void sw(Q* q, IT i, void* p) { if (p) { '+mk+' fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); }\n'
        b='static inline void sw(Q* q, void* p) { if (p) { '+mk+' fn_00b78d88(q, &s); } else fn_00b78d88(q, 0); }\n'
        for it in ('int',):
          for ptr in ('t->h[i] = Op(0);','Op& h = t->h[i]; h = Op(0);'):
            ad('00b585a0','._Z1fP1TiPv',SM%('',ct)+a.replace('IT',it)+'void f(T* t, int i, void* p) { Q* q = t->q; sw(q, i, p); fn_00b8313c(q->p + 104); '+ptr+' }')
        ad('00b590c4','._Z1fP1TPv',SM%('',ct)+b+'void f(T* t, void* p) { Q* q = t->q; sw(q, p); fn_00b8313c(q->p + 104); t->k = Op(0); }')
s0=o['00c63028'][0][1]
m=re.search(r'void cl\(bool k\) \{ (.*?) \} void clr\(\)',s0)[1]
LP='for (u32 i = 0; i < n; i++) d[i].~T();'
FR='fn_00b2e380(d, cap * sizeof(T)); cap = 0; d = 0;'
for i,b in enumerate(('if (d) { %s if (!k) goto fr; } z: n = 0; return; fr: %s goto z;'%(LP,FR),'if (d) { %s if (!k) { %s } } n = 0;'%(LP,FR),'if (d) { %s if (k == false) { %s n = k; } else n = 0; } else n = 0;'%(LP,FR),'if (d) { %s if (__builtin_expect(!k, 0)) { %s } } n = 0;'%(LP,FR),'if (d) { %s if (k) goto z; %s } z: n = 0;'%(LP,FR),'if (d) { %s if (k) { n = 0; return; } %s } n = 0;'%(LP,FR))):
  for ty,tm in (('bool','b'),('u8','h')):
    F.setdefault('00c63028',[]).append((str(i)+tm,s0.replace(m,b).replace('cl(bool k)','cl(%s k)'%ty).replace('a, bool k)','a, %s k)'%ty).replace('EEEb','EEE'+tm).replace('E48Eb','E48E'+tm)))
if __name__=='__main__': main()
