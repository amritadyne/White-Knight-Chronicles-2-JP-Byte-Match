exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
H='typedef long long s64; struct Mk { u16 a, b, c; }; struct Rs { Mk m_0, m_6; s16 r[32]; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
_G=G
def G(a,sg,m,O,**k):
  r=_G(a,sg,m,O,**k)
  sc,D=bat.score(a,['#include "wkc2.h"\n'+h+'void f(%s) { %s }\n// as ._Z1f%s %s\n'%(sg,b,m,a) for h,b in O]); print(sorted((s,i) for i,s in enumerate(sc))[:6])
def mk():
 out=[]
 E=('(B << 16) | ((s64)C << 32) | A','((s64)C << 32) | A | (B << 16)','A | ((s64)C << 32) | (B << 16)','(B << 16) | (((s64)C << 32) | A)','(B << 16) | (A | ((s64)C << 32))')
 F=lambda e,k: e.replace('A',k[0]).replace('B',k[1]).replace('C',k[2])
 for e in E[:4]:
  for e2 in E:
   for d in ('u16 *q0 = (u16*)&m, *q1 = q0 + 1, *q2 = q0 + 2; ','u16 *q0 = &m.a, *q1 = &m.b, *q2 = &m.c; '):
    out.append(H+'static inline s64 GM(const Mk& m) { return %s; } static inline void OM(Mk& m, s64 v) { %ss64 t = (%s) | v; *q0 = t; *q1 = t >> 16; *q2 = t >> 32; }\n'%(F(e,('m.a','m.b','m.c')),d,F(e2,('*q0','*q1','*q2'))))
    out.append(H+'static inline s64 GM(const Mk& m) { return %s; } static inline void OM(Mk& m, s64 v) { %ss64 t = v | (%s); *q0 = t; *q1 = t >> 16; *q2 = t >> 32; }\n'%(F(e,('m.a','m.b','m.c')),d,F(e2,('*q0','*q1','*q2'))))
 return out
HH=mk()
O=[]
for h in HH:
 for b in ('if ((u32)(n - 6) > 31) return; s16* q = &((s16*)p)[n]; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; fn_00a92520(); *q = v; OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); fn_00a91634();','if ((u32)(n - 6) > 31) return; s16* q = (s16*)((u32)p + n * 2); if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; fn_00a92520(); *q = v; OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); fn_00a91634();'):
  O.append((h,b))
G('00aa6e64','Rs* p, int n, int v','P2Rsii',O,w=700)
LP='for (int i = 6; i < 38; i++) if (%s) ((s16*)d)[i] = ((s16*)q)[i];'
O=[]
for h in HH:
 O.append((h,'s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } OM(d->m_0, GM(q->m_0));'%(LP%'(k >> i) & 1')))
 O.append((h,'s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } k = GM(q->m_0); OM(d->m_0, k);'%(LP%'(int)(k >> i) & 1')))
G('00aa7214','Rs* d, Rs* q','P2RsS0_',O,w=700)
O=[]
for h in HH:
 O.append((h,'s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6); %s OM(d->m_0, k); OM(d->m_6, j);'%(LP%'((k >> i) & 1) && ((j >> i) & 1)')))
 O.append((h,'s64 k = GM(q->m_0); if (k) { s64 j = GM(q->m_6); %s OM(d->m_0, k); OM(d->m_6, j); }'%(LP%'((int)(k >> i) & 1) && ((int)(j >> i) & 1)')))
G('00aa733c','Rs* d, Rs* q','P2RsS0_',O,w=700)
O=[]
for h in HH:
 for q in ('&((s16*)p)[n]','(s16*)((u32)p + n * 2)'):
  O.append((h,'if ((u32)(n - 38) <= 23) { if ((u32)(n - 6) > 31) *(%s) = v; return; } '%q+'if ((u32)(n - 6) > 31) return; s16* q = %s; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);'%q))
  O.append((h,'if ((u32)(n - 38) <= 23 && (u32)(n - 6) > 31) { *(%s) = v; return; } '%q+'if ((u32)(n - 6) > 31) return; s16* q = %s; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);'%q))
G('00a83318','Rs* p, int n, int v','P2Rsii',O,w=700)
