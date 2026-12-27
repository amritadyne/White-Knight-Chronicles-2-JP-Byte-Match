from rp1 import *
import re
s=open('/home/user/land/src/game/o3_00aec1b4.cpp').read().replace('_00aec1b4','').replace('extern "C" void stub_any();\n','extern "C" void stub_any();\n')
H=s[:s.index('void f(T* t)')].replace('fn_00aeba40','stub_00aeba40')+'extern "C" bool fn_00c5fde8(void*, const Op*);\n'
V=[]
for l in ('Ar<Op>::It e = t->a.en(); for (Ar<Op>::It i = t->a.bg(); i != e; ++i) { (*i).p->set(0); fn_00c5fde8(o, &*i); }','Ar<Op>::It i = t->a.bg(); Ar<Op>::It e = t->a.en(); for (; i != e; ++i) { (*i).p->set(0); fn_00c5fde8(o, &*i); }','Ar<Op>::It e = t->a.en(); for (Ar<Op>::It i = t->a.bg(); i != e; ++i) { Op& p = *i; p.p->set(0); fn_00c5fde8(o, &p); }'):
 for r in ('o->rsv(t->a.n);','u32 m = t->a.n; o->rsv(m);'):
  for sg in ('T* t, Ar<Op>* o','T* t, volatile Ar<Op>* o_c','T* t, Ar<Op>& o_'):
   V.append(H+'void f(%s) { %s%s %s t->a.clr(); if (t->o) t->o->v2(t); }\n// as ._Z1fP1TP2ArI2OpE 00aebf1c\n'%(sg,'Ar<Op>* o = (Ar<Op>*)o_c; ' if '_c' in sg else 'Ar<Op>* o = &o_; ' if 'o_' in sg else '',r,l))
   if '_c' in sg: V[-1]=V[-1].replace('_Z1fP1TP2Ar','_Z1fP1TPV2Ar')
   if 'o_)' in V[-1]: V[-1]=V[-1].replace('_Z1fP1TP2Ar','_Z1fP1TR2Ar')
go('00aebf1c',V)
