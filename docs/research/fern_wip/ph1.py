import pg4
from pg4 import *
F.clear()
a='00ae7210'; L=[]
n='struct D;\n'+X(a,'void fn_00ae6c50(D*)')+'struct Vt { void* p[4]; };\nextern "C" char lbl_01366330[], lbl_01366258[];\n'
for tv,tf in (('void* volatile','volatile int'),('void* volatile','int'),('void*','volatile int'),('void*','int'),('VP','int'),('VP','volatile int')):
  for bar in ('',' __asm__("" : : : "memory");'):
    for how in range(4):
      vp='struct VP { void* p; VP() {} VP(void* x) : p(x) {} };\n'
      st={0:'r.t.f = -1;%s r.t.vt = lbl_01366258;'%bar,1:'r.t.f = -1;%s r.t.sv(lbl_01366258);'%bar,2:'T* t = &r.t; t->f = -1;%s t->vt = lbl_01366258;'%bar,3:'r.t.ini();%s r.t.vt = lbl_01366258;'%bar}[how]
      for d in ('t.vt = lbl_01366330;','t.sv(lbl_01366330);'):
        L.append(n+vp+'struct T { %s vt; %s f; void ini() { f = -1; } void sv(void* v) { vt = v; } }; struct R { T t; R() {} ~R() { %s } };\nstruct Q { R r; Q(); };\nQ::Q() { %s fn_00ae6c50((D*)&r); }\n// as ._ZN1QC1Ev 0'%(tv,tf,d,st))
add(a,L)
if __name__=='__main__': run(3000)
