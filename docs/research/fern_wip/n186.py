import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d15d30'; s=rd('hk3_00d15af8').replace('00d15af8',a); i=s.index('void f_%s('%a); H=s[:i]; body=s[i:]; J=[]
bd=body[body.index('{')+1:body.rindex('}')]
for n in (4,8,16,24,32,36,40):
 for bt in ('char b[%d];','u32 b[%d];'):
  if bt[0]=='u':
    if n%16: continue
    nn=n//4
  else: nn=n
  for lp in ('Ot_X* o = a[i]; BT m.ins(o->nm(b), o);','BT Ot_X* o = a[i]; m.ins(o->nm(b), o);','BT const char* q = a[i]->nm(b); m.ins(q, a[i]);'):
    H2=H.replace('virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9();','virtual const char* nm(void* b); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9();')
    assert H2!=H
    y=H2+'struct Mp_X { u32 a[4]; Mp_X() __asm__("fn_01056a94"); void ins(const char* k, void* v) __asm__("fn_01056a84"); }; struct Rg_X { virtual void v0(); Mp_X m; Rg_X(Ct_X* c); };\nRg_X::Rg_X(Ct_X* c) {'+bd.replace('a[i]->go(t);','{ '+lp.replace('BT',bt%nn)+' }')+'}\n'
    J.append((y.replace('_X','_'+a),(n,bt,lp)))
sy='_ZN11Rg_%sC1EP11Ct_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
