from dt52 import *
from sweep import sweep
Ms={
 'plain':'struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\n',
 'end':'struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } void end() { fn_000bf800(this); } virtual ~M() { end(); } };\n',
 'mid':'struct Mo : Bs { char p[260]; void end() { fn_000bf800(this); } };\nstruct M : Mo { void* o; M(void* q) { o = q; } virtual ~M() { end(); } };\n',
 'midd':'struct Mo : Bs { char p[260]; };\nstruct M : Mo { void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\n',
 'mide':'struct Mo : Bs { char p[260]; Mo() {} ~Mo() {} };\nstruct M : Mo { void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\n',
 'end2':'static inline void en(void* p) { fn_000bf800(p); }\nstruct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { en(this); } };\n',
 'set':'struct M : Bs { char p[260]; void* o; void set(void* q) { o = q; } M(void* q) { set(q); } virtual ~M() { fn_000bf800(this); } };\n',
 'nob':'struct Bn { Bn() __asm__("fn_000bf7c0"); ~Bn() __asm__("fn_000bf80c"); virtual void f(); char p[264]; };\nstruct M : Bn { void* o; M(void* q) { o = q; } ~M() { fn_000bf800(this); } virtual void f(); };\n',
}
Ds={
 'mem':'struct D { M m; @F@ D(); };\nD::D() : m(this) { @B@ }\n',
 'init':'struct D { M m; @F@ void init() { @B@ } D(); };\nD::D() : m(this) { init(); }\n',
 'init0':'struct D0 { M m; @F@ D0() : m(this) {} void init() { @B@ } };\nstruct D : D0 { D(); };\nD::D() { init(); }\n',
 'body0':'struct D0 { M m; @F@ D0() : m(this) { @B@ } };\nstruct D : D0 { D(); };\nD::D() {}\n',
 'in':'struct W { M m; W(void* q) : m(q) {} };\nstruct D { W m; @F@ D(); };\nD::D() : m(this) { @B@ }\n',
 'in2':'struct W { M m; W(void* q) : m(q) {} };\nstruct W2 { W m; W2(void* q) : m(q) {} };\nstruct D { W2 m; @F@ D(); };\nD::D() : m(this) { @B@ }\n',
 'arr':'struct W { M m; W() : m(this) {} };\nstruct D { W m; @F@ D(); };\nD::D() { @B@ }\n',
 'base1':'struct W : M { W(void* q) : M(q) {} };\nstruct D { W m; @F@ D(); };\nD::D() : m(this) { @B@ }\n',
 'dm':'struct D : M { @F@ D(); };\nD::D() : M(this) { @B@ }\n',
 'dmnv':'struct D : M { @F@ D(); ~D(); };\nD::D() : M(this) { @B@ }\n',
}
H0=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; };\n'
if __name__=='__main__':
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  F1='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364;'
  BD='b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); a4328 = -1; a4320 = -1; a4324 = -1; a4304 = 0; a4364 = 0; a4300 = 0;'
  LL=loc('void*','0068a704','void*')+loc('void','0068b408','void*, int').replace('return 0;','')
  sweep('0068fa14',[(k+' '+j,R+H0+m+nn+LL+d.replace('@F@',F1).replace('@B@',BD)+'// as ._ZN1DC1Ev 0068fa14\n') for k,m in Ms.items() for j,d in Ds.items()],12)
