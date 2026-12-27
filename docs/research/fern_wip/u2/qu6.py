exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools,re
s=open(S+'/keep/hj_00b41b28.cpp').read(); print(s[-420:])
V=[]
i0=s.index('((Sw*)'); expr=re.search(r'\(\(Sw\*\).*?->v(?= =)',s)[0]; inner=expr[len('(('):-len(')->v')] if 0 else expr[1:-4]
for r in ('*(V4*)((char*)(%s) + 80)','((V4*)(%s))[5]','*(V4*)(80 + (char*)(%s))','*(V4*)(80 + (u32)(%s))','*(V4*)((u32)(%s) + 80)','*(&(%s)->v)','(%s)->z[5]','((%s) + 0)->v'):
  V.append(s.replace(expr,r%inner))
V.append(s.replace('struct Sw { char z[80]; V4 v; };','struct Sw { char z[80]; V4 v; void st(V4 x) { v = x; } };').replace(expr+' =','('+inner+')->st(').replace('; i++;','); i++;'))
V.append(s.replace('struct Sw { char z[80]; V4 v; };','struct Sw { char z[80]; V4 v; void st(const V4& x) { v = x; } };').replace(expr+' =','('+inner+')->st(').replace('; i++;','); i++;'))
V.append(s.replace('struct Sw { char z[80]; V4 v; };','struct Sw { V4 z[5]; V4 v; };'))
V+= [v.replace('u32','int') if 0 else v.replace('const V4* p','V4* p').replace('const V4* m_4','V4* m_4') for v in V]
import bat
r,D=bat.score('00b41b28',V,fl=['-O2']); print(r); k=r.index(min(r)); bat.show('00b41b28',D[k],300) if r[k] else open(S+'/gm/u2_00b41b28.cpp','w').write(V[k])
O=[]
h=open(S+'/keep/hj_00b5b7a0.cpp').read(); h=h[h.index('#include "wkc2.h"')+18:h.index('void f(')]
for it in ('u32','int'):
 for st in ('i *= t->m_58; i += t->m_52; ','i = i * t->m_58 + t->m_52; ','i = i * t->m_58; i = i + t->m_52; '):
  for s2 in ('i = (u32)t + i; i = i + t->m_16; const Ee* e = (const Ee*)i;','i = (u32)t + i + t->m_16; const Ee* e = (const Ee*)i;','const Ee* e = (const Ee*)((char*)t + i + t->m_16);','i += (u32)t; i += t->m_16; const Ee* e = (const Ee*)i;'):
   for l in ('Lk* l = (Lk*)(t->m_16 + ((char*)t + e->m_16));','const Lk* l = (const Lk*)((u32)t + e->m_16 + t->m_16);'):
    for q in ('(t->m_16 + ((char*)t + (l->b * t->m_122 + t->m_116)))','((char*)t + (l->b * t->m_122 + t->m_116) + t->m_16)','(t->m_16 + ((u32)t + (l->b * t->m_122 + t->m_116)))'):
     for lp in ('for (u32 k = 0; k < e->m_12; k++, l++)','u32 n = e->m_12; for (u32 k = 0; k < n; k++, l++)'):
      O.append((h,st+s2+' '+l+' '+lp+' if (l->a == 0) { *(M16*)o = *(const M16*)%s; return; } *o = vsplat(1.0f);'%q))
A('00b5b7a0','Tt* t, u32 i, V4* o','P2TtjPU8__vectorf',O,'void',900)
