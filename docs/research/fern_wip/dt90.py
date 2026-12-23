from dt75 import *
from dt86 import rd
if __name__=='__main__':
  for a,f in (('00291bd0','k3'),('00291a40','k4')):
   s=rd(S+'/'+f+'.cpp'); it=[]
   for ft in ('int','u16','u32'):
    for it_ in ('int i','u16 i','u32 i'):
     for q in ('u16','u32','int'):
      for r in ('int r = 0;','bool r = false;','u8 r = 0;'):
       t=s.replace('int fn_00189ed4',ft+' fn_00189ed4').replace('int i =',it_+' =').replace('Q* fn_00189e78(u16)',f'Q* fn_00189e78({q})').replace('int r = 0;',r)
       if q!='u16': t=t.replace('fn_00189e78(i)','fn_00189e78((u16)i)')
       it.append((f'{ft} {it_} {q} {r}',t))
       it.append((f'{ft} {it_} {q} {r} S',t.replace('X x; fn_00563c90(g, &x, q->b); '+r,r+' X x; fn_00563c90(g, &x, q->b);')))
   r=sweep(a,it,3); show(a,r[0][2],20)
  a='002aac04'; s=rd(S+'/k5.cpp'); it=[]
  H='extern "C" { void fn_00bc37a0(u32); void fn_00bc3740(u32); }\nstruct Hu { u32 p; Hu(u32 q) : p(q) { if (p) fn_00bc37a0(p); } ~Hu() { rel(); } void rel() { if (p) { fn_00bc3740(p); p = 0; } } bool ok() const { return p != 0; } Hu& operator=(const Hu& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };\n'
  s1=s.replace('#include "wkc2_ref.h"','#include "wkc2.h"').replace('Res r;','Hu r;').replace('Res(','Hu(').replace('void* fn_00bc47b0','u32 fn_00bc47b0').replace('struct T;',H+'struct T;',1).replace('(int)t->r.p','t->r.p')
  for c in ('!t->r.p','!t->r.ok()','t->r.p == 0'):
   for n in ('throw()',''):
    it.append((c+n,s1.replace('!t->r.p',c)))
  it.append(('res',s))
  r=sweep(a,it,3); show(a,r[0][2],60)
