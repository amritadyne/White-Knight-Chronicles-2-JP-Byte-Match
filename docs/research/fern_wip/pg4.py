import pg3
from pg3 import *
F.clear()
for a,g in (('00ae7210','00ae6c50'),('00ae730c','00ae6c50'),('00ae7dd8','00ae7814'),('00ae7ed4','00ae7814')):
  h='struct D;\n'+X(a,'void fn_%s(D*)'%g)
  for d in ('virtual ~B() {}','~B() {}'):
    for b,dd in (('struct B { virtual void v0(); @d };','struct D : B { int f; virtual void v0(); D(); };\nD::D() { f = -1; '),
                 ('struct B { virtual void v0(); @d };','struct D : B { int f; virtual void v0(); D(); };\nD::D() : f(-1) { '),
                 ('struct B { virtual void v0(); B() {} @d };','struct D : B { int f; virtual void v0(); D(); };\nD::D() : f(-1) { '),
                 ('struct H { int v; H() : v(-1) {} }; struct B { virtual void v0(); @d };','struct D : B { H f; virtual void v0(); D(); };\nD::D() { '),
                 ('struct B { virtual void v0(); @d int f; };','struct D : B { virtual void v0(); D(); };\nD::D() { f = -1; '),
                 ('struct B { virtual void v0() = 0; @d int f; B() : f(-1) {} };','struct D : B { virtual void v0(); D(); };\nD::D() { '),
                 ('struct B { virtual void v0(); @d };\nstruct C : B { int f; C() : f(-1) {} virtual void v0(); };','struct D : C { virtual void v0(); D(); };\nD::D() { ')):
      F.setdefault(a,[]).append(h+b.replace('@d',d)+'\n'+dd+'fn_%s(this); }\n// as ._ZN1DC1Ev 0'%g)
a='00acc2d0'
add(a,V(T.replace('struct Vt {','struct Vt { ')+'void f(@0) { if (a) fn_00acb11c(t, o, a, 0, c); else if (b) fn_00acbf3c(t, o, b, 0, c); else if (@1) { Md* m = o->m; @2 } }',['T* t, Op* o, void* a, void* b, void* c'],['!c'],['if (unlikely(m->ty == 16) && unlikely(m->a == 0) && m->id == (u32)t->n) { m->ow = 0; } else if (likely(t->n != 0)) { t->n->open(o); }','if (unlikely(m->ty == 16)) { if (likely(m->a != 0) || m->id != (u32)t->n) goto nx; m->ow = 0; return; } nx: Vt* n = t->n; if (unlikely(n == 0)) return; n->open(o);']))
F[a]+=[x.replace('t->n->open(o)','op(t->n, o)').replace('void f(','static inline void op(Vt* v, void* o) { v->open(o); }\nvoid f(') for x in F[a]]
F[a]+=[x.replace('else if (!c) {','else { if (c) return;') for x in F[a]]
if __name__=='__main__': run(1000)
