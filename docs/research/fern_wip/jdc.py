from jd6 import *
import random,itertools
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
st=B0[:-1].split('; '); random.seed(1)
J=[]
al={'m_160 = 0':['m_160 = 0','c0()','s0(0)','m_160 = (void*)(u32)m_205','sa(m_160, 0)','m_160 = m_148','m_148 = m_160 = 0','m_160 = zf()','z2(&m_160)','m_160 = kNull','{ void* const n = 0; m_160 = n; }']}
u=t.replace('En(const Sh* s);','En(const Sh* s); inline void c0() { m_160 = 0; } inline void s0(void* p) { m_160 = p; } template <class T> static void sa(T& d, T v) { d = v; } template <class T> static void sa(T*& d, int v) { d = (T*)v; } static void* zf() { return 0; } static void z2(void** p) { *p = 0; }')+''
u=u.replace('struct En :','static void* const kNull = 0; struct En :')
i=u.index('// as')
for x in al['m_160 = 0']:
  for pos in range(11):
    q=st[:-1]; q.insert(pos,x)
    if x=='m_148 = m_160 = 0': q.remove('m_148 = 0')
    J.append((u.replace(B0,'; '.join(q)+';'),(x,pos)))
ev(J,out='hp/jdc',top=5); raw(open(S+'/hp/jdc.cpp').read(),n=0,m=40)
