exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
from clm import climb
best=99
for bt,pt,e in itertools.product(('u32','void*','char*'),('Bk*','void*'),(0,1)):
 for ct in (0,1):
  h='#include "wkc2.h"\nstruct Bk { void* m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24; %s m_28; %s m_32; u32 m_36, m_40, m_44; CT }; struct Po { u32 m_0, m_4; %s m_8; u32 m_12, m_16, m_20; %s m_24; %s m_28; }; extern "C" void* fn_00bcdc60(u32);\nstatic inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'%(bt,bt,bt,pt,pt)
  Z='m_4 = 0; m_8 = 0; m_12 = 0; m_16 = 0; m_20 = 0; m_24 = 0; m_36 = 0; m_40 = 0; m_44 = 0; m_0 = 0;'
  h=h.replace('CT','' )
  body='Bk* b = (Bk*)fn_00bcdc60(48); '+re.sub(r'(m_\d+ = 0)',r'b->\1',Z)+' @@'
  if ct: body='Bk* b = (Bk*)fn_00bcdc60(48); '+re.sub(r'(m_\d+ = 0)',r'b->\1',Z).replace(' b->m_0 = 0;','')+' @@'
  L=['p->m_12 = n;','p->m_0 = d;','p->m_4 = c;','b->m_28 = a;','b->m_32 = a + n;','p->m_28 = b;','p->m_8 = a;','p->m_24 = b;']
  if ct: L=['b->m_0 = 0;']+L
  sg='%s a'%bt
  src=h+'void f(Po* p, %s a, u32 n, u32 c, u32 d) { %s }\n// as ._Z1fP2Po%sjjj 00b321c8\n'%(bt,body,{'u32':'j','void*':'Pv','char*':'Pc'}[bt])
  if bt=='void*': src=src.replace('b->m_32 = a + n','b->m_32 = (char*)a + n'); L=[x.replace('a + n','(char*)a + n') for x in L]
  b,z=climb('00b321c8',src,L,3,seed=len(L)+e)
  if b<best: best=b; open(S+('/keep/hj_%s.cpp' if b else '/gm/u2_%s.cpp')%'00b321c8','w').write(z)
  if b==0: raise SystemExit
