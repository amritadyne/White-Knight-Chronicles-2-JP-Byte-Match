import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c98920'; s=open('src/game/hk3_00c98cc0.cpp').read().replace('00c98cc0',a); J=[(s,'0')]
k='hkSpuUtil_%s(void* c);'%a; assert k in s
for d in ('void operator delete(void* p) { TM->deallocateChunk(p, ((hkReferencedObject_X*)p)->m_memSizeAndFlags, 13); }','void operator delete(void* p) { hkReferencedObject_X* b = static_cast<hkReferencedObject_X*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 13); }'):
  J.append((s.replace(k,d.replace('X',a)+' '+k),d[:60]))
sy='_ZN18hkSpuUtil_%sD0Ev'%a
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:8])
sys.path.insert(0,'.')
