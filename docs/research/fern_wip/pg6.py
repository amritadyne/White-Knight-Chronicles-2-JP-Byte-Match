import pg4
from pg4 import *
F.clear()
a='00ae7210'
N='inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nstruct D;\n'+X(a,'void fn_00ae6c50(@A)')
L=[]
for A in ('D*','u32','void*'):
  c={'D*':'this','u32':'(u32)this','void*':'this'}[A]
  n=N.replace('@A',A)
  for f in ('f = -1; fn_00ae6c50(%s);'%c,'D* t = this; t->f = -1; fn_00ae6c50(%s);'%c.replace('this','t'),'volatile int z; f = -1; fn_00ae6c50(%s);'%c):
    B='struct B { virtual void v0(); virtual ~B() {} int f; }; struct D : B { virtual void v0(); D() { %s } }; '%f
    L+=[n+B+'void f(void* p) { new (p) D; }',n+B+'void f(u32 p) { new ((void*)p) D; }',n+B+'void* f(void* p) { return new (p) D; }',n+B+'void f(D* p) { p = new ((void*)p) D(); }']
  G='extern "C" char lbl_01366330[], lbl_01366258[];\n'+n
  for gt in ('struct Gd { T* t; Gd(T* x) : t(x) {} ~Gd() { t->vt = lbl_01366330; } };',):
   for V_ in ('void*','u32','char*'):
    cc='(u32)' if V_=='u32' else ''
    pre=G+'struct T { %s vt; int f; }; struct R { T t; R() { t.f = -1; t.vt = %slbl_01366258; } ~R() { t.vt = %slbl_01366330; } };\n'%(V_,cc,cc)
    L+=[pre+'struct Q : R { Q() { fn_00ae6c50((%s)this); } };\nvoid f(void* p) { new (p) Q; }'%A,
        pre+'struct Q { R r; Q() { fn_00ae6c50((%s)&r); } };\nvoid f(void* p) { new (p) Q; }'%A,
        pre.replace('t.f = -1; t.vt = %slbl_01366258;'%cc,'')+'struct Q { R r; Q() { r.t.f = -1; r.t.vt = %slbl_01366258; fn_00ae6c50((%s)&r); } };\nvoid f(void* p) { new (p) Q; }'%(cc,A),
        pre.replace('t.f = -1; t.vt = %slbl_01366258;'%cc,'')+'struct Q { R r; Q() { r.t.f = -1; r.t.vt = %slbl_01366258; fn_00ae6c50((%s)&r); } Q(int); };\nQ::Q(int) { r.t.f = -1; r.t.vt = %slbl_01366258; fn_00ae6c50((%s)&r); }\n// as ._ZN1QC1Ei 0'%(cc,A,cc,A)]
add(a,L)
if __name__=='__main__': run(3000)
