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
 for e in E:
  for e2 in E:
   for par,arg,ref in (('const u16& a, const u16& b, const u16& c','(m).a, (m).b, (m).c',('a','b','c')),('const u16* a, const u16* b, const u16* c','&(m).a, &(m).b, &(m).c',('*a','*b','*c'))):
    P=par.replace('const ','')
    for vv in ('(%s) | v','v | (%s)'):
     out.append(H+'static inline s64 g(%s) { return %s; } static inline void o(%s, s64 v) { s64 t = %s; %s = t; %s = t >> 16; %s = t >> 32; }\n#define GM(m) g(%s)\n#define OM(m, v) o(%s, v)\n'%(par,F(e,ref),P,vv%F(e2,ref),ref[0],ref[1],ref[2],arg,arg))
 return out
HH=mk()
O=[]
for h in HH:
 for b in ('if ((u32)(n - 6) > 31) return; s16* q = &((s16*)p)[n]; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; fn_00a92520(); *q = v; OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); fn_00a91634();','if ((u32)(n - 6) > 31) return; s16* q = (s16*)((u32)p + n * 2); if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; fn_00a92520(); *q = v; OM(p->m_6, 1LL << n); OM(p->m_0, 1LL << n); fn_00a91634();'):
  O.append((h,b))
G('00aa6e64','Rs* p, int n, int v','P2Rsii',O,w=600)
LP='for (int i = 6; i < 38; i++) if (%s) ((s16*)d)[i] = ((s16*)q)[i];'
O=[]
for h in HH:
 O.append((h,'s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } OM(d->m_0, GM(q->m_0));'%(LP%'(k >> i) & 1')))
 O.append((h,'s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } k = GM(q->m_0); OM(d->m_0, k);'%(LP%'(int)(k >> i) & 1')))
G('00aa7214','Rs* d, Rs* q','P2RsS0_',O,w=600)
O=[]
for h in HH:
 O.append((h,'s64 k = GM(q->m_0); if (!k) return; s64 j = GM(q->m_6); %s OM(d->m_0, k); OM(d->m_6, j);'%(LP%'((k >> i) & 1) && ((j >> i) & 1)')))
 O.append((h,'s64 k = GM(q->m_0); if (k) { s64 j = GM(q->m_6); %s OM(d->m_0, k); OM(d->m_6, j); }'%(LP%'((int)(k >> i) & 1) && ((int)(j >> i) & 1)')))
G('00aa733c','Rs* d, Rs* q','P2RsS0_',O,w=600)
O=[]
for h in HH:
 for q in ('&((s16*)p)[n]','(s16*)((u32)p + n * 2)'):
  O.append((h,'if ((u32)(n - 38) <= 23) { if ((u32)(n - 6) > 31) *(%s) = v; return; } '%q+'if ((u32)(n - 6) > 31) return; s16* q = %s; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);'%q))
  O.append((h,'if ((u32)(n - 38) <= 23 && (u32)(n - 6) > 31) { *(%s) = v; return; } '%q+'if ((u32)(n - 6) > 31) return; s16* q = %s; if (((int)(GM(p->m_6) >> n) & 1) && *q == v) return; *q = v; OM(p->m_0, 1LL << n); OM(p->m_6, 1LL << n);'%q))
G('00a83318','Rs* p, int n, int v','P2Rsii',O,w=600)
