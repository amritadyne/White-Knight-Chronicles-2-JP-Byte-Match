import pg4
from pg4 import *
F.clear()
a='00ae7210'; L=[]
n='struct D;\n'+X(a,'void fn_00ae6c50(D*)')
for V_,Y in (('const void*','char'),('Vt*','Vt')):
 for sg,m in (('Q()','Ev'),('Q(int)','Ei')):
  for ctor in ('Q::%s { @o v = lbl_01366258; f = -1; vt = v; fn_00ae6c50((D*)this); }','Q::%s { f = -1; vt = lbl_01366258; fn_00ae6c50((D*)this); }','Q::%s { f = -1; vt = v = lbl_01366258; fn_00ae6c50((D*)this); }'):
   for g in ('struct Gd { @V v; T* t; Gd(T* x) : t(x) {} ~Gd() { v = lbl_01366330; t->vt = v; } };','struct Gd { T* t; @V v; Gd(T* x) : t(x) {} ~Gd() { t->vt = lbl_01366330; } };'):
    b=n+'struct Vt { void* p[4]; };\nextern "C" @Y lbl_01366330[], lbl_01366258[];\nstruct T { @V vt; int f; };\n'+g+'\nstruct Q : T { %s; };\n'%sg
    c=ctor%sg
    c=c.replace('{ ','{ Gd g(this); ',1).replace('@o v','g.v').replace('= v;','= g.v;').replace('v = lbl','g.v = lbl').replace('g.g.','g.')
    L.append((b+c+'\n// as ._ZN1QC1%s 0'%m).replace('@V',V_).replace('@Y',Y))
    L.append((b.replace('struct Q : T { %s; };\n'%sg,'')+'void f(T* t) { Gd g(t); g.v = lbl_01366258; t->f = -1; t->vt = g.v; fn_00ae6c50((D*)t); __asm__("" : : : "memory"); }').replace('@V',V_).replace('@Y',Y))
# real class, D derives from B, both with vptr; placement in wrapper classes
for w in ('struct B { virtual void v0(); int f; B() : f(-1) {} ~B() {} }; struct D : B { virtual void v0(); D() {} }; struct Q { D d; Q(int); }; Q::Q(int) { fn_00ae6c50(&d); }\n// as ._ZN1QC1Ei 0',
 'struct B { virtual void v0(); int f; ~B() {} }; struct D : B { virtual void v0(); D() {} }; struct Q { D d; Q(int); }; Q::Q(int) { d.f = -1; fn_00ae6c50(&d); }\n// as ._ZN1QC1Ei 0',
 'template <class X> struct B { virtual void v0(); int f; B() : f(-1) {} ~B() {} }; struct D : B<int> { virtual void v0(); D(int); }; D::D(int) { fn_00ae6c50(this); }\n// as ._ZN1DC1Ei 0'): L.append(n+w)
add(a,L)
if __name__=='__main__': run(3000)
