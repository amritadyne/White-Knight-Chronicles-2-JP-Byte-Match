exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
h=open(S+'/best/00b5b7a0.cpp').read() if 0 else open(S+'/keep/hj_00b5b7a0.cpp').read(); h=h[h.index('#include "wkc2.h"')+18:h.index('static inline char* el(')]
O=[]
S1=['i *= n; i += b;','i = i * n + b;']
S2=['char* c = (char*)t + i;','char* c = i + (char*)t;','i += (u32)t; char* c = (char*)i;','i = (u32)t + i; char* c = (char*)i;','char* c = (char*)t; c = c + i;','u32 c = i; c = (u32)t + c;']
S3=['return (char*)(c + t->m_16);','c += t->m_16; return (char*)c;','return (char*)(t->m_16 + c);','c = t->m_16 + c; return (char*)c;','return (char*)((u32)c + t->m_16);','return (char*)(t->m_16 + (u32)c);']
for ty in ('u32','int'):
 for a,b,c in itertools.product(S1,S2,S3):
  f='static inline char* el(const Tt* t, %s i, %s n, %s b) { %s %s %s }\n'%(ty,ty,ty,a,b,c)
  for l in ('const Lk* l = (const Lk*)((char*)t + e->m_16 + t->m_16);','const Lk* l = (const Lk*)(t->m_16 + ((char*)t + e->m_16));'):
   O.append((h+f,'const Ee* e = (const Ee*)el(t, i, t->m_58, t->m_52); %s for (u32 k = 0; k < e->m_12; k++, l++) if (l->a == 0) { *(M16*)o = *(const M16*)el(t, l->b, t->m_122, t->m_116); return; } *o = vsplat(1.0f);'%l))
A('00b5b7a0','Tt* t, u32 i, V4* o','P2TtjPU8__vectorf',O,'void',800)
