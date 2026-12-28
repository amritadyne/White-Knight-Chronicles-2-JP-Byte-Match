import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d15d30'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('Rg_%s::Rg_%s('%(a,a)); H=x[:i]; b=x[i:]; bd=b[b.index('{')+1:b.rindex('}')]
sg='Ct_%s* c'%a
fn='static inline void go_X(Rg_X* z, Ct_X* c) { %s }\n'.replace('X',a)%bd.replace('m.ins','z->m.ins')
J.append((H+fn+'Rg_X::Rg_X(Ct_X* c) { go_X(this, c); }\n'.replace('X',a),'inl'))
H2=H.replace('Rg_%s(Ct_%s* c); };'%(a,a),'Rg_%s(Ct_%s* c); void g(Ct_%s* c) { %s } };'%(a,a,a,bd))
J.append((H2+'Rg_X::Rg_X(Ct_X* c) { g(c); }\n'.replace('X',a),'mem'))
# base class w/ member map
H3=H.replace('struct Rg_%s { virtual void v0(); Mp_%s m; '%(a,a),'struct Rb_%s { virtual void v0(); }; struct Rg_%s : Rb_%s { virtual void v0(); Mp_%s m; '%(a,a,a,a))
J.append((H3+b,'base')); 
J.append((H+b.replace(') {',') : m() {',1),'init'))
H4=H.replace('Mp_%s() __asm__("fn_01056a94");'%a,'void in() __asm__("fn_01056a94"); Mp_%s() { in(); }'%a)
J.append((H4+b,'in')); J.append((H3.replace('Mp_%s() __asm__("fn_01056a94");'%a,'void in() __asm__("fn_01056a94"); Mp_%s() { in(); }'%a)+b,'base in'))
J.append((H.replace('Mp_%s() __asm__("fn_01056a94");'%a,'void in() __asm__("fn_01056a94");')+b.replace('{','{ m.in(); ',1),'body'))
J.append((H.replace('Mp_%s() __asm__("fn_01056a94");'%a,'Mp_%s() throw() __asm__("fn_01056a94");'%a)+b,'throw'))
for k in range(len(J)): 
  y,l=J[k]; J.append((y.replace('#include "wkc2.h"','#include "wkc2.h"',1).replace('Rg_%s::Rg_%s(Ct_%s* c) {'%(a,a,a),'Rg_%s::Rg_%s(Ct_%s* c0) { Ct_%s* c = c0;'%(a,a,a,a)),l+' cp'))
sy='_ZN11Rg_%sC1EP11Ct_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R])
