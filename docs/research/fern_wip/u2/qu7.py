exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools,re
O=[]
h=open(S+'/keep/hj_00b5b7a0.cpp').read(); h=h[h.index('#include "wkc2.h"')+18:h.index('void f(')]
AT=['char* at(u32 o) const { return (char*)this + o + m_16; }','char* at(u32 o) const { char* c = (char*)this + o; return c + m_16; }','char* at(u32 o) const { char* c = (char*)this + o; c += m_16; return c; }','char* at(int o) const { return (char*)this + o + (int)m_16; }','char* at(int o) const { char* c = (char*)this + o; return c + (int)m_16; }','char* at(u32 o) const { return m_16 + ((char*)this + o); }','char* at(u32 o) const { return &((char*)this)[o] + m_16; }','char* at(u32 o) const { return &(&((char*)this)[o])[m_16]; }']
for a in AT:
 hh=h.replace('u16 m_120, m_122; };','u16 m_120, m_122; %s };'%a)
 for ev in ('t->at(i * t->m_58 + t->m_52)','t->at(t->m_52 + i * t->m_58)','t->at(t->m_58 * i + t->m_52)'):
  for qv in ('t->at(l->b * t->m_122 + t->m_116)','t->at(t->m_122 * l->b + t->m_116)','t->at(t->m_116 + l->b * t->m_122)'):
   for lp in ('for (u32 k = 0; k < e->m_12; k++, l++)','u32 n = e->m_12; for (u32 k = 0; k < n; k++, l++)','for (int k = 0; k < e->m_12; k++, l++)'):
    for ity in (0,1):
     x='const Ee* e = (const Ee*)%s; const Lk* l = (const Lk*)t->at(e->m_16); %s if (l->a == 0) { *(M16*)o = *(const M16*)%s; return; } *o = vsplat(1.0f);'%(ev,lp,qv)
     O.append((hh,x))
A('00b5b7a0','Tt* t, u32 i, V4* o','P2TtjPU8__vectorf',O,'void',900)
