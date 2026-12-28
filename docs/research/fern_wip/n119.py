import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
a='00b45e64'; s=rd('sg_00b45ed8').replace('00b45ed8',a).replace('u8 y; int v4; s8 v; int z;','u8 y; int v4; int v8; int z;'); i=s.index('void f_'+a); J=[]
for sg in ('signed char','unsigned char'):
 for e in ('(A | B) | (C | F)','(A | B) | (F | C)','A | B | C | F','F | C | B | A','(F | C) | (A | B)','(F | C) | (B | A)','A | B | (F | C)'):
  for f in ('((k->b[3] << 12) & 0xff000)','((k->b[3] & 0xff) << 12)'):
   for ms in (0,1):
    M={'A':'(k->b[0] & 0xff)','B':'((k->b[1] << 8) & 0xff00)','C':'((k->b[2] << 16) & 0xff0000)','F':f}
    if ms: M['A']='(u8)k->b[0]'
    if ms and sg[0]=='s': M['B']='((k->b[1] & 0xff) << 8)'
    e2=re.sub('[ABCF]',lambda m:M[m[0]],e)
    J.append((s[:i].replace('signed char b',sg+' b')+'void f_%s(T_%s* t, Cb_%s* c, s8 i, Hv_%s* k) { S_%s* z = (S_%s*)t + i; z += 21; if (k->v == z->v8) return; z->v8 = k->v; c->w(((i & 255) * 32 + 6664) | 0x40000, %s); }\n'%(a,a,a,a,a,a,e2),(sg,e2)))
sy='_Z10f_%sP10T_%sP11Cb_%saP11Hv_%s'%(a,a,a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00e6cd98'; x=open(S+'/x9_%s.cpp'%a).read(); j=x.index('struct CP_%s :'%a); J=[(x[:j]+x[j:].replace('virtual void p2(); };','virtual void p2(); void operator delete(void* p) { hkReferencedObject_%s* b = static_cast<hkReferencedObject_%s*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 49); } };'%(a,a),1),0)]
sy='_ZN11CP_%sD0Ev'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
s=open('src/game/o0/fn_00a21064.c').read(); print(s[:s.index('void fn_00a21064')][-900:])
