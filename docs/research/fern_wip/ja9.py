from ja1 import *
s=open(S+'/hp/ja3.cpp').read(); init('00fc5e80',s)
i=s.index('Ob::Ob('); a='for (int i = 0; i < s->m_2c->m_10; i++) m_38[i] = s->m_2c->m_4[i];'
Q=[]
for e in ('m_38[i] = s->m_2c->m_4[i];','m_38[i] = *(s->m_2c->m_4 + i);','*(m_38.d + i) = s->m_2c->m_4[i];','m_38[(int)(s16)i] = s->m_2c->m_4[i];','m_38[i] = ((const S1*)s->m_2c->m_4)[i].v;','((S1*)m_38.d)[i].v = s->m_2c->m_4[i];','((S1*)m_38.d)[i] = ((const S1*)s->m_2c->m_4)[i];','m_38.d[i] = s->m_2c->g2(i);','{ const int r = s->m_2c->m_4[i]; m_38[i] = r; }','{ const int j = i; m_38[j] = s->m_2c->m_4[j]; }','{ s16* const p = m_38.d; const s16* const q = s->m_2c->m_4; p[i] = q[i]; }','{ const s16* const q = s->m_2c->m_4; const int r = q[i]; m_38[i] = r; }','m_38[i] = s->m_2c->m_4[i + 0];'):
  for h in ('for (int i = 0; i < s->m_2c->m_10; i++) ','for (int i = 0; s->m_2c->m_10 > i; ++i) ','for (int i = 0; i != s->m_2c->m_10; ++i) ','for (int i = 0, e = 0; i < s->m_2c->m_10; i++) '): Q.append(h+e)
s=s.replace('int m_10; };','int m_10; const s16& g2(int i) const { return m_4[i]; } }; struct S1 { s16 v; };',1)
J=[(s[:i]+s[i:].replace(a,q),q[:12]+q[-34:]) for q in Q]
ev(J,out='hp/ja9',top=8)
