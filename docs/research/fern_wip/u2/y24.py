exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y22.py').read(); exec(t[t.index("H='"):t.index("O=[]")])
h=HH[0]
_G=G
def G(a,sg,m,O,**k):
  pass
  sc,D=bat.score(a,['#include "wkc2.h"\n'+hh+'void f(%s) { %s }\n// as ._Z1f%s %s\n'%(sg,b,m,a) for hh,b in O]); z=sorted((s,i) for i,s in enumerate(sc)); print(a,z[:12]); bat.show(a,D[z[0][1]],700)
A='((s16*)d)[i] = ((s16*)q)[i];'
c1='((k >> i) & 1) && ((j >> i) & 1)'
O=[]
for dc in ('s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6);','s64 j, k = GM(q->m_0); if (!k) return; j = GM(q->m_6);'):
 for lp in ('for (int i = 6; i < 38; i++) if (%s) %s','for (int i = 6; i <= 37; i++) { if (%s) { s16 x = ((s16*)q)[i]; ((s16*)d)[i] = x; } %s'.replace(' %s',' }',1) if 0 else 'for (int i = 6; i < 38; i++) { if (!((k >> i) & 1)) continue; if (!((j >> i) & 1)) continue; '+A+' }'):
  l=lp%(c1,A) if '%s' in lp else lp
  for l2 in (l,l.replace(A,'*(s16*)((u32)d + i * 2) = *(s16*)((u32)q + i * 2);'),l.replace(A,'d->w[i] = q->w[i];'),l.replace(A,'*((s16*)d + i) = *((s16*)q + i);'),l.replace(A,'{ s16* x = (s16*)d + i; const s16* y = (s16*)q + i; *x = *y; }')):
   for hh in (h,h.replace('s16 r[32];','s16 r[32];')):
    hh=hh.replace('struct Rs { Mk m_0, m_6; s16 r[32]; };','struct Rs { union { struct { Mk m_0, m_6; s16 r[32]; }; s16 w[38]; }; };')
    O.append((hh,dc+' '+l2+' OM(d->m_0, k); OM(d->m_6, j);'))
    O.append((hh+'static inline void cp(Rs* d, const Rs* q, s64 k, s64 j) { %s }\n'%l2.replace('(s16*)q','(const s16*)q').replace('*(const','*(').replace('*(s16*)((u32)q','*(const s16*)((u32)q'),dc+' cp(d, q, k, j); OM(d->m_0, k); OM(d->m_6, j);'))
    O.append((hh+'static inline void ce(Rs* d, Rs* q, int i) { %s }\n'%(A),dc+' '+'for (int i = 6; i < 38; i++) if (%s) ce(d, q, i);'%c1+' OM(d->m_0, k); OM(d->m_6, j);'))
G('00aa733c','Rs* d, Rs* q','P2RsS0_',O)

w=O[13]; open(S+'/gm/u2_00aa733c.cpp','w').write('#include "wkc2.h"\n'+w[0]+'void f(Rs* d, Rs* q) { %s }\n// as ._Z1fP2RsS0_ 00aa733c\n'%w[1])
print(w)
O=[]
L='for (int i = 6; i < 38; i++) if ((k >> i) & 1) '+A
CP='static inline void cp(Rs* d, const Rs* q, s64 k) { for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((const s16*)q)[i]; }\n'
hh=h+CP
B='s64 k = GM(q->m_6); if (k) { cp(d, q, k); OM(d->m_6, k); } OM(d->m_0, GM(q->m_0));'
O.append((hh,B))
O.append((hh+'static inline void c2(Rs* d, Rs* q) { s64 k = GM(q->m_6); if (k) { cp(d, q, k); OM(d->m_6, k); } }\n','c2(d, q); OM(d->m_0, GM(q->m_0));'))
O.append((hh+'static inline void c2(Rs* d, Rs* q) { s64 k = GM(q->m_6); if (!k) return; cp(d, q, k); OM(d->m_6, k); }\n','c2(d, q); OM(d->m_0, GM(q->m_0));'))
O.append((hh+'static inline void c3(Rs* d, Rs* q) { OM(d->m_0, GM(q->m_0)); }\n','s64 k = GM(q->m_6); if (k) { cp(d, q, k); OM(d->m_6, k); } c3(d, q);'))
O.append((hh+'static inline void c3(Rs* d, const Rs* q) { s64 k = GM(q->m_0); OM(d->m_0, k); }\n','s64 k = GM(q->m_6); if (k) { cp(d, q, k); OM(d->m_6, k); } c3(d, q);'))
O.append((hh+'static inline void c4(Rs* d, const Rs* q, s64 k) { cp(d, q, k); OM(d->m_6, k); }\n','s64 k = GM(q->m_6); if (k) c4(d, q, k); OM(d->m_0, GM(q->m_0));'))
G('00aa7214','Rs* d, Rs* q','P2RsS0_',O)
O=[]
GT='static inline int gb(const Rs* p, int n) { return (int)(GM(p->m_6) >> n) & 1; }\nstatic inline void sv(Rs* p, int n, int v) { ((s16*)p)[n] = v; }\nstatic inline int gv(const Rs* p, int n) { return ((const s16*)p)[n]; }\n#define P_(p, n) (((s16*)p)[n])\n'
ST='static inline void sb(Rs* p, int n) { OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); }\n'
ST2='static inline void sb(Rs* p, int n) { s64 b = 1LL << n; OM(p->m_6, b); OM(p->m_0, b); }\n'
for x in (ST,ST2,ST.replace('OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n);','OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);')):
 for g1 in ('gb(p, n)','((int)(GM(p->m_6) >> n) & 1)'):
  for g2,g3 in (('gv(p, n)','sv(p, n, v);'),('P_(p, n)','P_(p, n) = v;')):
   O.append((h+GT+x,'if ((u32)(n - 6) > 31) return; if (%s && %s == v) return; fn_00a92520(); %s sb(p, n); fn_00a91634();'%(g1,g2,g3)))
O2=O
G('00aa6e64','Rs* p, int n, int v','P2Rsii',O)
O=[]
for hh,b in O2:
  b=b.replace('fn_00a92520(); ','').replace(' fn_00a91634();','')
  g3='sv(p, n, v);' if 'sv(' in b else 'P_(p, n) = v;'
  O.append((hh,'if ((u32)(n - 38) <= 23) { if ((u32)(n - 6) > 31) %s return; } '%g3+b))
  O.append((hh,'if ((u32)(n - 38) > 23) { %s } else if ((u32)(n - 6) > 31) %s'%(b,g3)))
G('00a83318','Rs* p, int n, int v','P2Rsii',O)
