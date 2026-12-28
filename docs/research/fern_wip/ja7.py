from ja1 import *
s=open(S+'/hp/ja3.cpp').read(); init('00fc5e80',s)
i=s.index('Ob::Ob('); a='for (int i = 0; i < s->m_2c->m_10; i++) m_38[i] = s->m_2c->m_4[i];'; assert a in s[i:]
A=['for (int i = 0; i < s->m_2c->m_10; i++) { const s16 v = s->m_2c->m_4[i]; m_38[i] = v; }','for (int i = 0; i < s->m_2c->m_10; ++i) { m_38.d[i] = s->m_2c->m_4[i]; }','{ int i = 0; while (i < s->m_2c->m_10) { m_38[i] = s->m_2c->m_4[i]; i++; } }','for (int i = 0; i < s->m_2c->m_10; i++) { const Mp& M = *s->m_2c; m_38[i] = M.m_4[i]; }','for (int i = 0; i < s->m_2c->sz(); i++) { m_38[i] = s->m_2c->gt(i); }','for (int i = 0; i < s->m_2c->sz(); i++) { m_38[i] = (s16)(int)s->m_2c->gt(i); }','for (int i = 0; i < s->m_2c->m_10; i++) { const int v = s->m_2c->m_4[i]; m_38[i] = (s16)v; }']
s=s.replace('int m_10; };','int m_10; int sz() const { return m_10; } s16 gt(int i) const { return m_4[i]; } };',1)
u=s.replace('const s16* m_4; u32 b, c;','const u16* m_4; u32 b, c;').replace('const s16* const w = ','const s16* const w = (const s16*)')
J=[]
for n,x in (('s',s),('u',u)):
  for k,q in enumerate([a]+A): J.append((x[:i]+x[i:].replace(a,q),(n,k)))
# u16 array element
ev(J,out='hp/ja7',top=8); r=open(S+'/hp/ja7.cpp').read(); show(r,w=130)
O=O_(r); print('\n'.join(O[175:192]))
