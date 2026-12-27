exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h=open(S+'/keep/hj_00b5b7a0.cpp').read(); h=h[h.index('#include "wkc2.h"')+18:h.index('void f(')]
F=['static inline char* el(const Tt* t, u32 i, u32 n, u32 b) { return (char*)t + (i * n + b) + t->m_16; }\n','static inline char* el(const Tt* t, u32 i, u32 n, u32 b) { char* c = (char*)t + (i * n + b); c += t->m_16; return c; }\n','static inline char* el(const Tt* t, u32 i, u32 n, u32 b) { i *= n; i += b; char* c = (char*)t + i; return c + t->m_16; }\n','static inline char* el(const Tt* t, u32 i, u32 n, u32 b) { char* c = (char*)t + b; c += i * n; return c + t->m_16; }\n','static inline char* el(const Tt* t, u32 i, u32 n, u32 b) { i = i * n + b; i += (u32)t; i += t->m_16; return (char*)i; }\n']
F+=[f.replace('u32 i, u32 n, u32 b','int i, int n, int b') for f in F[:4]]
F+=[f.replace('u32 i, u32 n','u32 i, u16 n') for f in F[:3]]
for ty,mg in (('u32','j'),('int','i'),('u16','t')):
 O=[]
 for f in F:
  for l in ('const Lk* l = (const Lk*)((char*)t + e->m_16 + t->m_16);','char* z = (char*)t + e->m_16; z += t->m_16; const Lk* l = (const Lk*)z;'):
   for lp in ('for (u32 k = 0; k < e->m_12; k++, l++)','for (int k = 0; k < e->m_12; k++, l++)'):
    for a in ('i, t->m_58, t->m_52',):
     O.append((h+f,'const Ee* e = (const Ee*)el(t, %s); %s %s if (l->a == 0) { *(M16*)o = *(const M16*)el(t, l->b, t->m_122, t->m_116); return; } *o = vsplat(1.0f);'%(a,l,lp)))
 A('00b5b7a0','Tt* t, %s i, V4* o'%ty,'P2Tt%sPU8__vectorf'%mg,O,'void',800)
