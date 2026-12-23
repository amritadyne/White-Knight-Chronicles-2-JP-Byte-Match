from dt52 import *
if __name__=='__main__':
  from dtt import best
  H0=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; };\n'
  M='struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\n'
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  F1='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364; '
  BD='{ b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); a4328 = -1; a4320 = -1; a4324 = -1; a4304 = 0; a4364 = 0; a4300 = 0; }'
  LL=loc('void*','0068a704','void*')+loc('void','0068b408','void*, int').replace('return 0;','')
  Mv='struct Mo : Bs { char p[260]; void end() { fn_000bf800(this); } ~Mo() { end(); } };\n'
  T={
   'empty':(M,'struct Em {};\nstruct D : Em { M m; '+F1+'D(); };\nD::D() : m(this) '+BD),
   'ctorinl':(M,'struct D0 { M m; '+F1+'D0() : m(this) '+BD+' };\nstruct D : D0 { D(); };\nD::D() {}'),
   'ctorinl2':(M,'struct D0 { M m; '+F1+'D0() : m(this) {} void init() '+BD+' };\nstruct D : D0 { D(); };\nD::D() { init(); }'),
   'initm':(M,'struct D { M m; '+F1+'void init() '+BD+' D(); };\nD::D() : m(this) { init(); }'),
   'pub':(M,'struct D0 { M m; D0() : m(this) {} };\nstruct D : D0 { '+F1+'D(); };\nD::D() '+BD),
   'pubd':(M,'struct D0 { M m; D0() : m(this) {} ~D0() {} };\nstruct D : D0 { '+F1+'D(); };\nD::D() '+BD),
   'pubdd':(M,'struct D0 { M m; D0() : m(this) {} ~D0() {} };\nstruct D1 : D0 {};\nstruct D : D1 { '+F1+'D(); };\nD::D() '+BD),
   'tplb':('template <class T> struct Mt : Bs { char p[260]; T* o; Mt() { o = static_cast<T*>(this); } virtual ~Mt() { fn_000bf800(this); } };\n','struct D : Mt<D> { '+F1+'D(); ~D(); };\nD::D() '+BD),
   'new':(M,'struct D0 { M m; '+F1+'D0() : m(this) '+BD+' };\nextern "C" void fn_0068fa14(void* p) { new (p) D0; }'),
   'novM':('struct M : Bs { char p[260]; void* o; M(void* q); virtual ~M() { fn_000bf800(this); } };\ninline M::M(void* q) : o(q) {}\n','struct D { M m; '+F1+'D(); };\nD::D() : m(this) '+BD),
  }
  for k,(m,d) in T.items():
    best.pop('0068fa14',None); print('#',k,end=' ')
    pn='inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n' if k=='new' else ''
    D('0068fa14',R+pn+H0+m+nn+LL+d+'\n','.fn_0068fa14' if k=='new' else '._ZN1DC1Ev')
  D('0050a2ac',R+H0+M+'struct A { A() __asm__("fn_0050f1cc"); ~A() __asm__("fn_0050bf68"); char p[992]; };\nstruct B { B() __asm__("fn_004e2334"); ~B() __asm__("fn_004e2f60"); char p[164]; };\nstruct C { C() __asm__("fn_004dfde4"); int x[7]; };\nstruct D { virtual void f(); M m; char z[12]; A a; B b; C c; double d; u64 u1 : 1, u2 : 1, u3 : 1, u4 : 61; u32 v1 : 1, v2 : 1, v3 : 1, v4 : 29; D(); };\nD::D() : m(this) { }\n','._ZN1DC1Ev')
