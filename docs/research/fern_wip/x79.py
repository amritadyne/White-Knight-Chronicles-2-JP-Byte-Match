from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00fc67c0').read().replace('EP2Wdb','EP2Wd6hkBool'); open('build/try/q_a.cpp','w').write(open('build/try/q_a.cpp').read() if 0 else s)
P='u32 lo = (i + m_8)'
for a,t,x,y in (('00cb8570','u32','j','i'),('00cb86e0','u64','i','e')):
  s=open(K%a).read()
  ki='m_0[%s].k = m_0[%s].k;'%(y,x); vi='m_0[%s].v = m_0[%s].v;'%(y,x)
  L=[]
  for vv in ('gv(m_0, X)','gv(m_0 + X)','gr(m_0, X)','((E*)((char*)m_0 + X * sizeof(E)))->v','((E*)((u32)m_0 + X * sizeof(E)))->v','((E*)(X * sizeof(E) + (u32)m_0))->v','(*(E (*)[1])(m_0 + X))[0].v','((E*)((u32)m_0 + (u32)(X * sizeof(E))))->v','*(%s*)((char*)&m_0->v + X * sizeof(E))'%t,'m_0[X & 0xffffffffu].v','m_0[(long)X].v','m_0[(short)0 + X].v'):
    for w in ('m_0[Y].v','gr(m_0, Y)','((E*)((u32)m_0 + Y * sizeof(E)))->v'):
      L.append(ki+' '+w.replace('Y',y)+' = '+vv.replace('X',x)+';')
  L+= ['m_0[%s] = m_0[%s];'%(y,x),'const %s kk = m_0[%s].k; m_0[%s].k = kk; m_0[%s].v = m_0[%s].v;'%(t,x,y,y,x),vi+' '+ki,'cp(m_0[%s], m_0[%s]);'%(y,x)]
  R(a,[(ki+' '+vi,L),('void Mp::rm',['typedef Mp::E ME; static inline %s gv(const ME* e, u32 i) { return e[i].v; } static inline %s gv(const ME* e) { return e->v; } static inline %s& gr(ME* e, u32 i) { return e[i].v; } static inline void cp(ME& a, const ME& b) { a.k = b.k; a.v = b.v; } void Mp::rm'%(t,t,t)])])
