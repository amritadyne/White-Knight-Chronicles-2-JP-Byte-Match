import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00dbce9c'; s=rd('hk3_00dbd188').replace('00dbd188',a); i=s.index('Ag_%s* f_%s('%(a,a)); J=[]
p='const Cd_X& a, const Cd_X& b, const In_X& i, Mg_X* m'.replace('X',a)
H=s[:i].replace('SA_%s(%s) __asm__("fn_00db51d0")'%(a,p),'SA_%s(%s) __asm__("fn_00db4e78")'%(a,p)); assert H!=s[:i]
for k in ('SA_','SX_'):
 for gl in ('b, a','a, b'):
  for gp in ('a, b','b, a'):
    J.append((H+'Ag_X* f_X(const Cd_X& a, const Cd_X& b, const In_X& i, Mg_X* m) {{ if (!m) return new {0}X(a, b, i, m); const Ty t = i.m_64->ge(a, b, i); switch (t) {{ case T1: return new {0}X(a, b, i, m); case T2: return new GP_X({2}, m); case T0: return new GL_X({1}, i, m, t); default: return 0; }} }}\n'.format(k,gl,gp).replace('_X','_'+a),(k,gl,gp)))
sy='_Z10f_%sRK11Cd_%sS1_RK11In_%sP11Mg_%s'%(a,a,a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00e392c0'; s=open('src/game/hkt_fire2.cpp').read(); i=s.index('struct hkpListener_00e39d70'); H=s[:i].replace('00e39d70',a); J=[]
H+='struct hkpListener_X { virtual void v0(); virtual void v1(); virtual void callback(void* w); };\nstruct hkpWorld_X { char pad[344]; hkArray<hkpListener_X*> m_listeners; };\n'
for b in ('int size = ls.getSize(); for (int i = size - 1; i >= 0; i--) { if (ls.getSize() < size) { i -= size - ls.getSize(); size = ls.getSize(); } BODY }','int size = ls.getSize(); for (int i = size - 1; i >= 0; i--) { const int n = ls.getSize(); if (n < size) { i -= size - n; size = n; } BODY }','int size = ls.getSize(); int i = size - 1; while (i >= 0) { int d = size - ls.getSize(); if (d > 0) { i -= d; size = ls.getSize(); } BODY i--; }','int i = ls.getSize() - 1; int size = ls.getSize(); for (; i >= 0; i--) { if (size > ls.getSize()) { i -= size - ls.getSize(); size = ls.getSize(); } BODY }'):
 for vb in (0,1):
  body='if (ls[i] != 0) { HK_TIMER(*hkMonitorStream__m_instance, "TtpostSimCb", 12); ls[i]->callback(world); HK_TIMER(*hkMonitorStream__m_instance, "Et", 12); }'
  J.append(((H+'extern "C" void fn_X(hkpWorld_X* world) { hkArray<hkpListener_X*>& ls = world->m_listeners; %s cleanupNullPointers(reinterpret_cast<hkArray<void*>&>(ls)); }\n'%b.replace('BODY',body)).replace('_X','_'+a),(b[:80],vb)))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
