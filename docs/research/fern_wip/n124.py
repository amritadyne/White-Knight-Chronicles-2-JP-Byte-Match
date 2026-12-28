import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00fdd984'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('float Wc_%s::ad'%a); J=[]
for cc in ('const Cd_X* c = ow(h);','const Cd_X& c = *ow(h);','const Bh_X* k = h; const Cd_X* c = ow(k);','u32 cu = (u32)ow(h); const Cd_X* c = (const Cd_X*)cu;','unsigned long long cu = (u32)ow(h); \n#define c ((const Cd_X*)(u32)cu)\n'):
 for sg in ('const Bh_X* h, int i','const Bh_X* h0, int i'):
  for sh in ('const Sh_X* s = c->m_0; if (s && c != m_20)','if (c->m_0 && c != m_20)','const Sh_X* s = c->m_0; if (!s) return m_12->m_4; if (c != m_20)'):
   for ca in ('Fp fn = m_32.m_0->ge(m_24, s->m_12).f3; fn(*m_20, *c, m_32, *m_12, m_16);','m_32.m_0->ge(m_24, s->m_12).f3(*m_20, *c, m_32, *m_12, m_16);','const In_X& in = m_32; Fp fn = in.m_0->ge(m_24, s->m_12).f3; fn(*m_20, *c, in, *m_12, m_16);'):
    b='float Wc_X::ad(%s) { %s%s %s { if (m_8->en(*m_20, *c)) { %s } } return m_12->m_4; }\n'%(sg,'const Bh_X* h = h0; ' if 'h0' in sg else '',cc,sh,ca)
    if 'Cd_X& c' in cc: b=b.replace('*c)','c)').replace('*c,','c,').replace('c->m_0','c.m_0').replace('c != m_20','&c != m_20')
    if ' s ' not in sh: b=b.replace('s->m_12).','c%sm_0->m_12).'%('.' if 'Cd_X& c' in cc else '->'))
    J.append(((x[:i]+b).replace('_X','_'+a),(cc,sg[-12:],sh[:30],ca[:20])))
sy='_ZN11Wc_%s2adEPK11Bh_%si'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
