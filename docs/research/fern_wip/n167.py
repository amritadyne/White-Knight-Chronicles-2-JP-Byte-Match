import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
import swd,bat
a='00cf3c40'; x=open(S+'/x9_%s.cpp'%a).read(); T=bat.target(a); k=0; J=[]
for t,ar,pre in (('Wp','Wp(this)','struct Wp { void* p; Wp(void* q) : p(q) {} };'),('Wq','q','struct Wq { void* p; }; '),('Wu','w(this)','struct Wu { u32 p; }; static inline Wu w(void* p) { Wu u; u.p = (u32)p; return u; }'),('int','(int)this',''),('u16','(u32)this',''),('s16','(u32)this',''),('u8','(u32)this',''),('char','(u32)this',''),('void* __restrict__','this',''),('...','this',''),('...','(u32)this',''),('...','(int)this',''),('Wn','wn(this)','union Wn { void* p; u32 u; }; static inline Wn wn(void* p) { Wn u; u.p = p; return u; }'),('volatile int','(int)this',''),('En','(En)(u32)this','enum En { EA, EB = 0xffffffff };'),('En','(En)(u32)this','enum En { EA, EB = 100 };')):
  y=x.replace('struct Mp_%s {'%a,pre+' struct Mp_%s {'%a).replace('Mp_%s(void* p) __asm__'%a,'Mp_%s(%s) __asm__'%(a,t)).replace('m_20(this)','m_20(%s)'%ar)
  k+=1; r=swd.compf('_Z10f_%sv'%a,k,y,HF); print(t,ar, 'x '+str(swd.ERR)[-120:] if r=='x' else (bat.sc(T,r[1]),[q for q in r[1] if 'r4,' in q][:5]))
