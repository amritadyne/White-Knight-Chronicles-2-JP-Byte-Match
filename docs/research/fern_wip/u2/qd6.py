from alt import *
import itertools,bat
def tr(a,V,w=500):
  V=list(dict.fromkeys(V)); r,D=bat.score(a,V,fl=['-O2']); k=r.index(min(r)); print(a,sorted(r)[:6]); bat.show(a,D[k],w); open(S+('/gm/u2_%s.cpp' if r[k]==0 else '/keep/hj_%s.cpp')%a,'w').write(V[k])
for a in ('00b5c6a8','00b5c5f8'):
  s=src(a); V=[]; m=re.search(r'for \((\w+) i = 0; i < h->m_20; i\+\+(, e\+\+)?\)|for \(u32 i = h->m_20; i; i--, e\+\+\)',s)[0]
  for x in ('u32 n = h->m_20; for (u32 i = 0; i < n; i++, e++)','u32 n = h->m_20; for (; n; n--, e++)','u32 n = h->m_20; for (u32 i = 0; i != n; i++, e++)','int n = h->m_20; for (int i = 0; i != n; i++, e++)','int n = h->m_20; for (int i = 0; i < n; i++, e++)','const u32 n = h->m_20; const u32 m = h->m_22; for (u32 i = 0; i < n; i++, e++)','for (u32 i = 0, n = h->m_20; i < n; ++i, ++e)'):
    V.append(s.replace(m,x))
  tr(a,V)

s=src('00b5d114'); V=[]
m=re.search(r'if \(p->m_36.*?p->m_32\+\+;',s)[0]
s0=s
for m36 in ('N4* m_36','u32 m_36'):
 for n52 in ('N4* n_52','u32 n_52'):
  z=s.replace('N4* m_36',m36).replace('N4* n_52',n52)
  A='p->m_36 = %si;'%('(u32)' if 'u32' in m36 else ''); B='p->n_52 = %si;'%('(u32)' if 'u32' in n52 else ''); C='%s->n = i;'%('((N4*)p->n_52)' if 'u32' in n52 else 'p->n_52')
  for c in ('if (p->m_36 == 0) A else C B N','if (p->m_36) C else A B N','if (p->m_36 == 0) { A B } else { C B } N','if (p->m_36 == 0) { A B N } else { C B N }','if (p->m_36 == 0) A else C N B','if (p->m_36 == 0) { B A } else { C B } N','if (p->m_36) { C B N } else { A B N }'):
   for N in ('p->m_32++;','p->m_32 = p->m_32 + 1;'):
    x=c.replace('A',A,1) if 0 else ' '.join({'A':A,'B':B,'C':C,'N':N}.get(w,w) for w in c.split())
    V.append(z.replace(m,x)); V.append(V[-1].replace('struct N4 { u32 a','struct N4 { const char* a').replace('i->a = fn','i->a = (const char*)fn').replace('i->a = q','i->a = (const char*)q'))
tr('00b5d114',V)
