exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h=open(S+'/keep/hj_00b5b7a0.cpp').read(); h=h[h.index('#include "wkc2.h"')+18:h.index('void f(')]
for a in ('char* at(u32 o) const { char* c = (char*)this + o; c += m_16; return c; }','char* at(u32 o) const { char* c = (char*)this + o; return m_16 + c; }'):
 hh=h.replace('u16 m_120, m_122; };','u16 m_120, m_122; %s };'%a)
 for p in ('i = (u32)t->at(i * t->m_58 + t->m_52); const Ee* e = (const Ee*)i;','i = i * t->m_58 + t->m_52; i = (u32)t->at(i); const Ee* e = (const Ee*)i;','i = i * t->m_58 + t->m_52; const Ee* e = (const Ee*)t->at(i);','i *= t->m_58; i += t->m_52; i = (u32)t->at(i); const Ee* e = (const Ee*)i;','i = i * t->m_58; i = i + t->m_52; const Ee* e = (const Ee*)t->at(i);','u32 q = t->m_58; q = i * q; q += t->m_52; const Ee* e = (const Ee*)t->at(q);'):
  for pp in (p,p.replace('i * t->m_58','(int)i * t->m_58')):
   for l in ('Lk* l = (Lk*)t->at(e->m_16);','u32 z = e->m_16; const Lk* l = (const Lk*)t->at(z);'):
    for lp in ('for (u32 k = 0; k < e->m_12; k++, l++)','for (int k = 0; k < e->m_12; k++, l++)','u16 n = e->m_12; for (u32 k = 0; k < n; k++, l++)','int n = e->m_12; for (int k = 0; k < n; k++, l++)','for (u16 k = 0; k < e->m_12; k++, l++)'):
     for qv in ('t->at(l->b * t->m_122 + t->m_116)',):
      O.append((hh,'%s %s %s if (l->a == 0) { *(M16*)o = *(const M16*)%s; return; } *o = vsplat(1.0f);'%(pp,l,lp,qv)))
A('00b5b7a0','Tt* t, u32 i, V4* o','P2TtjPU8__vectorf',O,'void',900)
