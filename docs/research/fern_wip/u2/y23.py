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
O=[]
L='for (int i = 6; i < 38; i++) if ((k >> i) & 1) '+A
hh=h
O.append((hh+'static inline void cp(Rs* d, Rs* q) { s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } }\n'%L,'cp(d, q); OM(d->m_0, GM(q->m_0));'))
O.append((hh+'static inline void cp(Rs* d, Rs* q) { s64 k = GM(q->m_6); if (!k) return; %s OM(d->m_6, k); }\n'%L,'cp(d, q); OM(d->m_0, GM(q->m_0));'))
O.append((hh+'static inline Rs* cp(Rs* d, Rs* q) { s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } return d; }\n'%L,'d = cp(d, q); OM(d->m_0, GM(q->m_0));'))
O.append((hh,'Rs* e = d; Rs* r = q; s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } OM(e->m_0, GM(r->m_0));'%L))
O.append((hh,'s16* x = (s16*)d; s16* y = (s16*)q; s64 k = GM(q->m_6); if (k) { %s OM(d->m_6, k); } OM(d->m_0, GM(q->m_0));'%L.replace('((s16*)d)','x').replace('((s16*)q)','y')))
G('00aa7214','Rs* d, Rs* q','P2RsS0_',O,w=700)
