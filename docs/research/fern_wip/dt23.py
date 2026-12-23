from dt17 import *
from dt15 import H,IT,BKX,RL,CP
import itertools
if __name__=='__main__':
 for k in itertools.product(('a','c'),BKX,RL,CP):
  for j,(d,c) in enumerate((('','D::D() { a = 0; r.p = 0; fn_0068e848(this); }\n'),('D0_','D::D() { fn_0068e848(this); }'))):
   print(''.join(k),j,end=' ')
   D('0068ec40',H(2,20,*k)+F('0068e848','void','void*')+('struct D { virtual ~D(); char q[144]; int a; Ref r; D(); };\n' if not j else 'struct R0 : Ref { R0() { p = 0; } ~R0() {} };\nstruct D { virtual ~D(); char q[144]; int a; R0 r; D(); };\nD::D() { a = 0; fn_0068e848(this); }\n')+(c.replace('D0_','D') if not j else ''),'._ZN1DC1Ev')
 for b in ('u32 h = fn_00bc47f0(X, 0); t->a = 0; t->h = h;','t->h = fn_00bc47f0(X, 0); t->a = 0;','t->a = 0; t->h = fn_00bc47f0(X, 0);','t->h = fn_00bc47f0(X, 0); t->a = false;'):
  for ty in ('u8','bool'):
   D('000c617c',R+'extern "C" u32 fn_00bc47f0(void*, int);\nstruct T { '+ty+' a; char p[11]; Ref<1> r; u32 h; };\nextern "C" void fn_000c617c(T* t, const Ref<1>& o) { Ref<1>& r = t->r; r = o; RefItem* e = r.p->e; '+b.replace('X','(char*)*(int*)e->a.p + e->k')+' }\n','.fn_000c617c')
