from alt import *
import itertools,bat
def tr(a,V,w=500):
  V=list(dict.fromkeys(V)); r,D=bat.score(a,V,fl=['-O2']); k=r.index(min(r)); print(a,sorted(r)[:6]); bat.show(a,D[k],w); open(S+('/gm/u2_%s.cpp' if r[k]==0 else '/keep/hj_%s.cpp')%a,'w').write(V[k])
for a in ('00b5ce1c','00b5ceb0'):
  s=src(a); V=[]
  for ty in ('const char* a; u32 b, c;','u32 a; void* b; u32 c;','void* a; void* b; void* c;','u32 a, b; void* c;','char* a; char* b; u32 c;'):
    z=re.sub(r'struct It \{[^}]*\}','struct It { %s }'%ty,s)
    z=re.sub(r'i->b = k;','i->b = (__typeof__(i->b))k;',z); z=re.sub(r'i->c = v;','i->c = (__typeof__(i->c))v;',z); z=re.sub(r'i->a = ([^;]*);',r'i->a = (__typeof__(i->a))\1;',z); V.append(z)
  tr(a,V)
s=src('00b5d024'); V=[]
for ty in ('const char* a','void* a','float a_; u32 a'):
  z=s.replace('struct N6 { u32 a, b, c, d, e;','struct N6 { %s; u32 b, c, d, e;'%ty); z=re.sub(r'i->a = fn_00b63da8\(n\)',r'i->a = (__typeof__(i->a))fn_00b63da8(n)',z); V.append(z)
tr('00b5d024',V)
s=src('00b5d114'); V=[]
for ty in ('const char* a','void* a'):
 for bb in ('u32 b, c','void *b, *c'):
  z=s.replace('struct N4 { u32 a, b, c;','struct N4 { %s; %s;'%(ty,bb)); z=re.sub(r'i->a = fn_00b63da8\(n\)',r'i->a = (__typeof__(i->a))fn_00b63da8(n)',z).replace('i->a = q','i->a = (__typeof__(i->a))q')
  for c in ('if (p->m_36 == 0) { p->m_36 = i; p->n_52 = i; } else { p->n_52->n = i; p->n_52 = i; }','if (p->m_36 == 0) p->m_36 = i; else p->n_52->n = i; p->n_52 = i;','if (p->m_36) p->n_52->n = i; else p->m_36 = i; p->n_52 = i;'):
   V.append(re.sub(r'if \(p->m_36.*?p->n_52 = i;',c,z))
   V.append(V[-1].replace('p->m_32++;','p->m_32 = p->m_32 + 1;')); V.append(re.sub(r'(p->n_52 = i;)( \})? p->m_32\+\+;',r'p->m_32++; \1\2',V[-2]))
tr('00b5d114',V)
for a in ('00b5c6a8','00b5c5f8'):
  s=src(a); V=[]; m=re.search(r'for \((\w+) i = 0; i < h->m_20; i\+\+, e\+\+\)',s)[0]
  for x in ('u32 n = h->m_20; for (u32 i = 0; i < n; i++, e++)','u32 n = h->m_20; for (; n; n--, e++)','u32 n = h->m_20; for (u32 i = 0; i != n; i++, e++)','int n = h->m_20; for (int i = 0; i != n; i++, e++)','int n = h->m_20; for (int i = 0; i < n; i++, e++)','const u32 n = h->m_20; const u32 m = h->m_22; for (u32 i = 0; i < n; i++, e++)','for (u32 i = 0, n = h->m_20; i < n; ++i, ++e)'):
    V.append(s.replace(m,x))
  tr(a,V)
