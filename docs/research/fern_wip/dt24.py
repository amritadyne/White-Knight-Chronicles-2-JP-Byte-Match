from dt17 import *
P2='struct P { u32* p; ~P() { if (p) { fn_00032f00(*p); p = 0; } } };\n'
if __name__=='__main__':
 C='struct C : RefBase { u32 a; float b, c, d; };\n'
 A6='u64, u64, float, float, float, float'; P6='u64 a, u64 b, float c, float d, float e, float f'
 D('0018c5f4',R+C+f'extern "C" void fn_0018c3c8({A6}, C, C, float);\nextern "C" void fn_0018c5f4({P6}, C x) {{ fn_0018c3c8(a, b, c, d, e, f, x, x, 1.0f); }}\n','.fn_0018c5f4')
 D('0018c3c8',R+C+f'extern "C" void fn_0018c1fc({A6}, C, C, float, float);\nstatic inline void in({P6}, C x, C y, float g, float h) {{ fn_0018c1fc(a, b, c, d, e, f, x, y, g, h); }}\nextern "C" void fn_0018c3c8({P6}, C x, C y, float g) {{ in(a, b, c, d, e, f, x, y, g, 1.0f); }}\n','.fn_0018c3c8')
 EXC='struct Ex {};\n'
 D('002d515c',R+EXC+'struct T { u32 a, b, c; void al() throw(); };\nvoid T::al() throw() { u32 n = (c + 15) & ~15; if (b > n) c = n; else throw Ex(); }\n','._ZN1T2alEv')
 D('0009bcdc',R+'extern "C" void fn_00bc3c50(void* mem, void* p, int numBytes, int cls);\nstruct tlsr { void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0;\n'+F('0009af28','void','void*')+'struct Bs { virtual ~Bs() {} u16 sz; void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Bs*)p)->sz, 21); } };\nstruct D : Bs { virtual ~D(); };\nD::~D() { fn_0009af28(this); }\n',D0)
 VB='struct Vb { int b, n, c, d; ~Vb() { b = 0; n = 0; c = 0; d = 0; } };\n'
 D('0019a15c',R+VB+F('000866c8','void','void*')+'struct D { virtual void f(); Vb v; ~D() { fn_000866c8(this); } };\nstruct G { char p[384]; D d; };\nextern G g_G;\nextern "C" void fn_0019a15c() { g_G.d.~D(); }\n','.fn_0019a15c')
 for t in ('struct E { char p[8]; ~E() { fn_0007d598(this); fn_0007d598(this); } };\n','struct B_ { char p[8]; ~B_() { fn_0007d598(this); } };\nstruct E : B_ { ~E() { fn_0007d598(this); } };\n'):
  D('00197d38',R+F('0007d598','void','void*')+t+'struct G { E e[17]; ~G() {} };\nextern G g_G;\nextern "C" void fn_00197d38() { g_G.~G(); }\n','.fn_00197d38')
 for m in ('struct Bs { virtual ~Bs() {} };\nstruct M : Bs { virtual ~M() {} };\n','struct Bs { Bs(); virtual ~Bs() {} };\ninline Bs::Bs() {}\nstruct M : Bs { };\n'):
  D('00647664',R+F('00bc2f10','void','void*, const char*, int')+F('006475e0','void','void*')+'extern const char S_a[];\n'+m+'struct D : M { char n[32]; char q[2231]; u8 z; D(); virtual ~D(); };\nD::D() { fn_00bc2f10(n, S_a, 32); n[31] = 0; z = 0; fn_006475e0(this); }\n','._ZN1DC1Ev')
 PL=F('00bc4790','void','void*, void*')+'static inline void play(void* g, const Res& r) { fn_00bc4790(g, r.p); }\n'
 D('000ccfd4',R+G+PL+'struct T { char p[312]; void* m; };\nextern "C" void fn_000ccfd4(T* t) { if (t->m) play(G_h, Res(t->m)); }\n','.fn_000ccfd4')
 D('000461ec',R+F('0002b48c','void','void*, int')+F('00064498','void','void*')+'extern "C" __attribute__((noinline)) void stub_00043250(void*) { __asm__(""); }\nstruct Bs { Bs() __asm__("fn_0004b95c"); ~Bs() __asm__("fn_0004b3a4"); char p[372]; };\nstruct D : Bs { int a[5]; int b; D(); };\nD::D() { fn_0002b48c(&b, 2); fn_00064498(a); stub_00043250(this); }\n','._ZN1DC1Ev')
 D('003c7ca4',R+F('00034a8c','void*','void*')+'inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nvoid operator delete(void* p, void* q) __asm__("fn_00bc39d0");\nstruct Q { Q(int) __asm__("fn_005458ac"); int x; };\nstruct T { char p[152]; Q* q; };\nextern "C" void fn_003c7ca4(T* t) { t->q = new (fn_00034a8c(t)) Q(76 << 16); }\n','.fn_003c7ca4')
 D('0054ccd4',R+'extern "C" { u32 fn_0054bb50(); int fn_005a6cfc(); u32 fn_0056fc44(void*, int); }\nstruct O { O(u32) __asm__("fn_00561e10"); ~O() __asm__("fn_0056f254"); char p[32]; };\nextern "C" u32 fn_0054ccd4() { O o(fn_0054bb50()); return fn_0056fc44(&o, fn_005a6cfc()); }\n','.fn_0054ccd4')
 D('00563dcc',R+F('00563c90','void','void*, void*, u16')+'struct X { X() __asm__("fn_00556538"); ~X() __asm__("fn_00556554"); char p[32]; };\nextern "C" X fn_00563dcc(void* t, u16 k) { X x; fn_00563c90(t, &x, k); return x; }\n','.fn_00563dcc')
 D('00231218',R+F('00032f00','void','u32')+P2+'struct M { ~M() __asm__("fn_000330c8"); int x; };\nstruct D { char p[44]; P a; M b; ~D(); };\nD::~D() {}\n',D1)
 V=F('00086c5c','void','void*')+F('00086c80','void','void*')+F('00087edc','u8','void*, void*, void*')+'struct V { char p[%d]; V() { fn_00086c5c(this); } ~V() { fn_00086c80(this); } };\n'
 for a,x,ar,ex in (('00088340','00086aec','void*','void* c'),('000883e4','00086b30','float','float c'),('00088488','00086b74','int','int c')):
  for n in (32,):
   D(a,R+V%n+F(x,'void','void*, '+ar)+f'extern "C" u8 fn_{a}(void* t, void* b, {ex}) {{ V v; fn_{x}(&v, c); return fn_00087edc(t, b, &v); }}\n','.fn_'+a)
 D('00542788',R+F('0054256c','void','void*')+F('00542648','void','void*')+'struct E { char p[16]; ~E() { fn_00542648(this); } };\nstruct D { char p[24]; E e[16]; ~D(); };\nD::~D() { fn_0054256c(this); }\n',D1)
 D('0081bb8c',R+F('000bf800','void','void*')+BS('000bf80c','')+'struct M : Bs { virtual ~M() { fn_000bf800(this); } char p[272]; };\nstruct N { ~N() __asm__("fn_0004694c"); int x; };\nstruct D { int a; M m; N n; ~D(); };\nD::~D() {}\n',D1)
 D('0062a980',R+F('00046278','void','void*')+'struct Bs { virtual ~Bs() {} };\nstruct D : Bs { char p[32]; int a; char q[160]; u32 b : 4, c : 1, d : 11; u16 e; u16 f, g; D(); virtual ~D(); };\nD::D() { e = 0; c = 0; g = 0; a = 0; f = 0; fn_00046278(q); }\n','._ZN1DC1Ev')
