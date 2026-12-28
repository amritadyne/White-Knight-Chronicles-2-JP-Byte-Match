from ja1 import *
s=open(S+'/hp/ja3.cpp').read(); init('00fc5e80',s)
i=s.index('  if (', s.index('Ob::Ob(')); j=s.index('  m_18.m_0 = k'); b=s[i:j]
SH='for (int i = 0; i < s->m_2c->m_10; i++) m_38[i] = s->m_2c->m_4[i];'
J=[(s,'0')]
J.append((s[:i]+'  int i;\n'+b.replace('for (int i','for (i')+s[j:],'shared'))
J.append((s[:i]+'  m_38.ssv(k, -1);\n'+b.replace('m_38.ssv(k, -1);','')+s[j:],'one'))
J.append((s[:i]+'  const bool ne = s->m_2c->m_10 != k; m_38.ssv(k, -1);\n'+b.replace('m_38.ssv(k, -1);','').replace('s->m_2c->m_10 != k','ne')+s[j:],'one-b'))
m=re.search(r'for \(int i = 0; i < s->m_2c->m_10; i\+\+\) (\{ const int.*?)\n',b); 
print(b)
for n,q in (('w','{ int i = 0; do { m_38[i] = s->m_2c->m_4[i]; i++; } while (i < s->m_2c->m_10); }'),('gd','if (s->m_2c->m_10 > 0) { int i = 0; do { m_38[i] = s->m_2c->m_4[i]; i++; } while (i < s->m_2c->m_10); }'),('c','cpy_(m_38, s);'),('p','{ const Mp* M = s->m_2c; for (int i = 0; i < M->m_10; M = s->m_2c, i++) m_38[i] = M->m_4[i]; }'),('cma','for (int i = 0; i < s->m_2c->m_10; ) { m_38[i] = s->m_2c->m_4[i]; i++; }'),('ref','for (int i = 0; i < s->m_2c->m_10; i++) { s16& r = m_38[i]; r = s->m_2c->m_4[i]; }'),('ref2','for (int i = 0; i < s->m_2c->m_10; i++) { const s16& r = s->m_2c->m_4[i]; m_38[i] = r; }'),('u','for (u32 i = 0; i < (u32)s->m_2c->m_10; i++) { m_38[i] = s->m_2c->m_4[i]; }'),('l','for (long i = 0; i < s->m_2c->m_10; i++) { m_38[i] = s->m_2c->m_4[i]; }')):
  x=s[:i]+b.replace(SH,q)+s[j:]; x=x.replace('Ob::Ob(','static inline void cpy_(Ar<s16>& a, const Sk* s) { for (int i = 0; i < s->m_2c->m_10; i++) a[i] = s->m_2c->m_4[i]; }\nOb::Ob(')
  J.append((x,n))
ev(J,out='hp/ja8',top=8); r=open(S+'/hp/ja8.cpp').read(); show(r,w=130)
