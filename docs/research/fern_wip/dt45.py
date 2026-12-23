from dt43 import *
if __name__=='__main__':
  X=X0%12
  RD='typedef volatile int __attribute__((may_alias)) vai;\nstruct RefI2 { int k; char** a; };\nstruct Rk : Ref<1> { Rk(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };\nstatic inline char* dat(Rk& r) { RefI2* i = (RefI2*)r.p->e; return *i->a + i->k; }\n'
  D('000f18f4',R+RD+'extern "C" { u32 fn_00bc5000(void*, u32); RefBlock<1>* fn_00be2c84(void*, u32); void fn_00bc5010(void*, u32, void*, u32); }\nextern "C" Rk fn_000f18f4(void* s, u32 n, void* h) { u32 l = fn_00bc5000(s, n); Rk r(fn_00be2c84(h, l)); fn_00bc5010(dat(r), l, s, n); return r; }\n','.fn_000f18f4')
  D('00be1670',R+RD+'extern "C" { RefBlock<1>* fn_00be1620(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566e4(void*, u32); }\nextern "C" Rk fn_00be1670(void* a, void* b, u32 n) { Rk r(fn_00be1620(a, n)); char* d = dat(r); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566e4(d, n); return r; }\n','.fn_00be1670')
  D('00be131c',R+RD+'extern "C" { RefBlock<1>* fn_00be12cc(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566d4(void*, u32, int); }\nextern "C" Rk fn_00be131c(void* a, void* b, u32 n) { Rk r(fn_00be12cc(a, n)); char* d = dat(r); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566d4(d, n, 0); return r; }\n','.fn_00be131c')
  PQ=R+PF+'extern "C" { P fn_00159954(void*); u8 fn_00be83ec(const P&); }\nstruct N0 { void* v; char p[16]; N0* n; char q[8]; u16 f; };\nextern "C" void stub_any();\nextern "C" void __attribute__((noinline)) stub_0016d7dc(void*, N0*, const P&) { stub_any(); }\nstruct T { char p[4260]; N0* h; };\nstatic inline u8 fl(N0* n) { return (n->f & 128) != 0; }\n'
  for b in ('bool b = false; if (fn_00be83ec(fn_00159954(n->v))) b = !(n->f & 128);','bool b; { P q = fn_00159954(n->v); b = fn_00be83ec(q) && !(n->f & 128); }','u8 b = 0; { P q = fn_00159954(n->v); if (fn_00be83ec(q)) b = !(n->f & 128); }','u8 b; { P q = fn_00159954(n->v); b = fn_00be83ec(q) && !fl(n); }'):
   for l in ('for (N0* n = t->h; n; n = n->n) { if (!n->v) continue; @ }','N0* n = t->h; while (n) { if (n->v) { @ } n = n->n; }'):
    D('0016f508',PQ+'extern "C" void fn_0016f508(T* t) { '+l.replace('@',b+' if (b) stub_0016d7dc(t, n, fn_00159954(n->v));')+' }\n','.fn_0016f508')
  H0=F('000bf800','void','void*')+'struct Bs { Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); int x; };\n'
  M='struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } virtual ~M() { fn_000bf800(this); } };\n'
  nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
  FL='N n; char z[4020]; int a4296, a4300, a4304; char y[12]; int a4320, a4324, a4328; int u; void* a4336; u8 b4340, b4341; char w[18]; int k; int a4364; D(); };\nD::D() '
  BD=' { b4341 = 1; a4296 = 0; b4340 = 0; a4336 = stub_0068a704(this); stub_0068b408(this, 0); a4328 = -1; a4320 = -1; a4324 = -1; a4304 = 0; a4364 = 0; a4300 = 0; }\n'
  LL=loc('void*','0068a704','void*')+loc('void','0068b408','void*, int').replace('return 0;','')
  MM='struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } M() { o = this; } virtual ~M() { fn_000bf800(this); } };\n'
  MI='struct M : Bs { char p[260]; void* o; M() : o(this) {} virtual ~M() { fn_000bf800(this); } };\n'
  tests={
   'bcls':(M,'struct D : M { ',': M(this)'),
   'bcls_nv':(MM,'struct D { M m; ',''),
   'bcls_ni':(MI,'struct D { M m; ',''),
   'w2':(MM,'struct W { M m; };\nstruct D : W { ',''),
   'w3':(MM,'struct W { M m; W() {} ~W() {} };\nstruct D : W { ',''),
   'w4':(MM,'struct W : M { W() {} virtual ~W() {} };\nstruct D { W m; ',''),
   'w5':(MM,'struct W { M m; };\nstruct W2 : W {};\nstruct D : W2 { ',''),
   'w6':(M,'struct W { M m; W(void* q) : m(q) {} };\nstruct D { W m; ',': m(this)'),
   'w7':('struct M : Bs { char p[260]; void* o; M(void* q) { o = q; } ~M() { fn_000bf800(this); } };\n','struct D : M { ',': M(this)'),
   'nonv':('struct Bv { Bv() __asm__("fn_000bf7c0"); ~Bv() __asm__("fn_000bf80c"); virtual void f(); char p[264]; };\nstruct M : Bv { M() {} ~M() { fn_000bf800(this); } virtual void f(); };\n','struct D : M { void* o; ',': o(this)'),
   'nonv2':('struct Bv { Bv() __asm__("fn_000bf7c0"); ~Bv() __asm__("fn_000bf80c"); virtual void f(); char p[264]; };\nstruct M : Bv { void* o; M() { o = this; } ~M() { fn_000bf800(this); } virtual void f(); };\n','struct D { M m; ',''),
  }
  from dtt import best
  for k,(m,d,i) in tests.items():
    best.pop('0068fa14',None); print('#',k); D('0068fa14',R+H0+m+nn+LL+d+FL+i+BD,'._ZN1DC1Ev')
