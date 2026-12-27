from alt2 import R
import re
R('00fc67c0',[('zzzz',['zzzz'])],sym='._ZN2Ri2awEP2Wd6hkBool')
R('00df4a30',[('void fn_00e4217c(Wd* w)',['void fn_00e4217c(Wd* w, Is* i)']),('fn_00e4217c(m_8)',['fn_00e4217c(m_8, m_200)']),('u32 z[4]; Op(En* e)',['u32 z[2]; Op(En* e)','u32 z[3]; Op(En* e)'])],show=500)
for a,x,y in (('00cb8570','j','i'),('00cb86e0','i','e')):
  o='m_0[%s].v = m_0[%s].v;'%(y,x)
  R(a,[(o,['m_0[%s].v = (&m_0[%s])->v;'%(y,x),'{ const E& s = m_0[%s]; m_0[%s].v = s.v; }'%(x,y),'{ E& d = m_0[%s]; d.v = m_0[%s].v; }'%(y,x),'{ const E* s = m_0 + %s; m_0[%s].v = s->v; }'%(x,y),'m_0[%s].v = m_0[(int)%s].v;'%(y,x),'m_0[(int)%s].v = m_0[(int)%s].v;'%(y,x),'m_0[(int)%s].v = m_0[%s].v;'%(y,x),'{ E* q = m_0; q[%s].v = q[%s].v; }'%(y,x),'*(&m_0[0].v + 2 * %s) = *(&m_0[0].v + 2 * %s);'%(y,x),'{ const E* p = m_0; const u32 k = %s; m_0[%s].v = p[k].v; }'%(x,y)]),
   ('m_0[%s].k = m_0[%s].k;'%(y,x),['{ E* q = m_0; q[%s].k = q[%s].k; }'%(y,x),'m_0[(int)%s].k = m_0[(int)%s].k;'%(y,x)])])
