import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00a7db48'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
for t in ('int','u32','void*','s64','long'):
  for s in ('static int __attribute__((noinline)) stub_00a7X(int, int, void*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }','extern int fn_00a7X(int, int, void*, void*);'):
    y=x.replace('int fn_00a7X(int, int, void*, void*);',s.replace('int stub','int stub')).replace('int fn_00a7db48','%s fn_00a7db48'%t)
    if t!='int': y=y.replace('static int __','static %s __'%t).replace('{ int r;','{ %s r;'%t).replace('extern int fn_00a7X','extern %s fn_00a7X'%t)
    if 'stub' in s: y=y.replace('return fn_00a7X','return stub_00a7X')
    J.append((y,(t,s[:12])))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
a='00dea528'; x=open(S+'/x9_%s.cpp'%a).read(); J=[(x.replace('s16 m_memSizeAndFlags','u16 m_memSizeAndFlags'),0),(x.replace('b->m_memSizeAndFlags, 44','(u16)b->m_memSizeAndFlags, 44'),1)]
sy='_ZN11CI_00dea398D0Ev';R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
