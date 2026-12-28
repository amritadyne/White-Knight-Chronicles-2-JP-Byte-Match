import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
a='00b45e64'; s=rd('sg_00b45ed8').replace('00b45ed8',a).replace('u8 y; int v4; s8 v; int z;','u8 y; int v4; int v8; int z;').replace('signed char b[4]','unsigned char b[4]'); i=s.index('void f_'+a); J=[]
import itertools
T=['k->b[0]','(k->b[1] << 8)','(k->b[2] << 16)','(k->b[3] << 24)']
for e in ('(k->b[0] | (k->b[1] << 8)) | ((k->b[2] << 16) | (F))','((k->b[1] << 8) | k->b[0]) | ((F) | (k->b[2] << 16))','k->b[0] | (k->b[1] << 8) | (k->b[2] << 16) | (F)','(F) | (k->b[2] << 16) | (k->b[1] << 8) | k->b[0]','((k->b[2] << 16) | (F)) | (k->b[0] | (k->b[1] << 8))'):
  for f in ('(k->b[3] & 0xff) << 12','(k->b[3] << 12) & 0xff000','k->b[3] << 12'):
    for g in ('i & 255','(u8)i'):
      for o in ('((%s) * 32 + 6664) | 0x40000'%g,'0x40000 | ((%s) * 32 + 6664)'%g):
        J.append((s[:i]+'void f_%s(T_%s* t, Cb_%s* c, s8 i, Hv_%s* k) { S_%s* z = (S_%s*)t + i; z += 21; if (k->v == z->v8) return; z->v8 = k->v; c->w(%s, %s); }\n'%(a,a,a,a,a,a,o,e.replace('F',f)),(e,f,o)))
sy='_Z10f_%sP10T_%sP11Cb_%saP11Hv_%s'%(a,a,a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00e6cd98'; s=rd('hk3_00e6cef0').replace('00e6cef0',a); s=s.replace('virtual void p2(); };\nCP_%s::~'%a,'virtual void p2(); };\nCP_%s::~'%a); J=[(s,0)]
x=s.replace('hkArray_%s<Det_%s>& d = m_d; for (int i = d.m_size - 1; i >= 0; i--) d[i].m_a'%(a,a),'hkArray_%s<Det_%s>& d = m_d; for (int i = d.m_size - 1; i >= 0; i--) d[i].m_a'%(a,a)); J.append((x,1))
sy='_ZN11CP_%sD0Ev'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
