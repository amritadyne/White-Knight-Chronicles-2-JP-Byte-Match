from dt75 import *
from dt86 import rd
if __name__=='__main__':
  a='002aac04'; s=rd(S+'/k5.cpp'); it=[]
  H='struct Hv { void* p; Hv(void* q) : p(q) { if (p) fn_00bc37a0(p); } ~Hv() { rel(); } void rel() { if (p) { fn_00bc3740(p); p = 0; } } bool ok() const { return p != 0; } bool nil() const { return p == 0; } u32 id() const { return (u32)p; } int st() const { return p ? 1 : 0; } Hv& operator=(const Hv& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };\n'
  s1=s.replace('Res r;','Hv r;').replace('Res(','Hv(').replace('struct T;',H+'struct T;',1)
  for c in ('!t->r.ok()','t->r.nil()','t->r.id() == 0','!t->r.st()','t->r.ok() == false','*(u32*)&t->r == 0'):
   for n in ('t->c = 0; t->b = 0;','t->b = 0; t->c = 0;'):
    for bt in ('u8 b; int c;','bool b; int c;','u8 b; void* c;','bool b; void* c;'):
     it.append((c+n+bt,s1.replace('!(int)t->r.p',c).replace('t->c = 0; t->b = 0;',n).replace('u8 b; int c;',bt)))
  r=sweep(a,it,3); show(a,r[0][2],60)
