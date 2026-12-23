from dt24 import *
if __name__=='__main__':
 for n in (8,16,24):
  V=F('00086c5c','void','void*')+F('00086c80','void','void*')+F('00087edc','u8','void*, void*, void*')+'struct V { char p[%d]; V() { fn_00086c5c(this); } ~V() { fn_00086c80(this); } };\n'%n
  for a,x,ar,ex in (('00088340','00086aec','void*','void* c'),('000883e4','00086b30','float','float c'),('00088488','00086b74','int','int c')):
   D(a,R+V+F(x,'void','void*, '+ar)+f'extern "C" u8 fn_{a}(void* t, void* b, {ex}) {{ V v; fn_{x}(&v, c); return fn_00087edc(t, b, &v); }}\n','.fn_'+a)
 C='struct C : RefBase { u32 a; float b, c, d; };\n'
 A6='u64, u64, float, float, float, float'; P6='u64 a, u64 b, float c, float d, float e, float f'
 D('0018c5f4',R+C+f'extern "C" void fn_0018c3c8({A6}, C, C, float);\nextern "C" void fn_0018c5f4({P6}, C x) {{ float g = 1.0f; fn_0018c3c8(a, b, c, d, e, f, x, x, g); }}\n','.fn_0018c5f4')
 for h in ('static inline void in(%s, C x, C y, float g) { fn_0018c1fc(a, b, c, d, e, f, x, y, g, 1.0f); }\n',):
  D('0018c3c8',R+C+f'extern "C" void fn_0018c1fc({A6}, C, C, float, float);\n'+h%P6+f'extern "C" void fn_0018c3c8({P6}, C x, C y, float g) {{ C p(x); C q(y); fn_0018c1fc(a, b, c, d, e, f, p, q, g, 1.0f); }}\n','.fn_0018c3c8')
  D('0018c3c8',R+C.replace('struct C : RefBase { u32 a; float b, c, d;','struct C : RefBase { u32 a; float b, c, d; C(const C& o) : a(o.a), b(o.b), c(o.c), d(o.d) {}')+f'extern "C" void fn_0018c1fc({A6}, C, C, float, float);\n'+h%P6+f'extern "C" void fn_0018c3c8({P6}, C x, C y, float g) {{ in(a, b, c, d, e, f, x, y, g); }}\n','.fn_0018c3c8')
 D('002d51d0',R+'struct Ex {};\nstruct T { u32 a, b, c; u32 al(u32) throw(); };\nu32 T::al(u32 k) throw() { u32 n = k + c; if (b > n) { c = n; return k; } throw Ex(); }\n','._ZN1T2alEj')
 D('002d51d0',R+'struct Ex {};\nstruct T { u32 a, b, c; u32 al(u32) throw(); };\nu32 T::al(u32 k) throw() { u32 n = k + c; if (b > n) c = n; else throw Ex(); return k; }\n','._ZN1T2alEj')
 for z in ('extern "C" void* fn_0009af28x();','struct tlsr { void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0;\n#define TL tls_00bdd1b0_0.f_0\n','extern __thread void* tls_00bdd1b0_0;\n#define TL tls_00bdd1b0_0\n','struct tlsr { char p[4]; void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0;\n#define TL tls_00bdd1b0_0.f_0\n'):
  if 'x()' in z: continue
  D('0009bcdc',R+'extern "C" void fn_00bc3c50(void* mem, void* p, int numBytes, int cls);\n'+z+F('0009af28','void','void*')+'struct Bs { virtual ~Bs() {} u16 sz; void operator delete(void* p) { fn_00bc3c50(TL, p, ((Bs*)p)->sz, 21); } };\nstruct D : Bs { virtual ~D(); };\nD::~D() { fn_0009af28(this); }\n',D0)
 VB='struct Vb { int b, n, c, d; ~Vb() { b = 0; n = 0; c = 0; d = 0; } };\n'
 for vm in ('struct Vm : Vb {};\n','struct Vm : Vb { ~Vm() {} };\n','struct Vx : Vb {};\nstruct Vm : Vx {};\n'):
  D('0019a15c',R+VB+vm+F('000866c8','void','void*')+'struct D { virtual void f(); Vm v; ~D() { fn_000866c8(this); } };\nstruct G { char p[384]; D d; };\nextern G g_G;\nextern "C" void fn_0019a15c() { g_G.d.~D(); }\n','.fn_0019a15c')
 E1='struct E { char p[8]; ~E() { fn_0007d598(this); fn_0007d598(this); } };\n'
 D('00197d38',R+F('0007d598','void','void*')+'struct B_ { char p[8]; ~B_() { fn_0007d598(this); } };\nstruct E : B_ { ~E() { fn_0007d598(this); } };\n'+'extern E g_E[17];\nextern "C" void fn_00197d38() { E* e = g_E + 16; do { e->~E(); e--; } while (e != g_E - 1); }\n','.fn_00197d38')
 D('00197d38',R+F('0007d598','void','void*')+E1+'extern E g_E[17];\nextern "C" void fn_00197d38() { for (int i = 16; i >= 0; i--) g_E[i].~E(); }\n','.fn_00197d38')
 for m in ('struct Rt { virtual ~Rt(); };\nstruct Bs : Rt { char n[32]; Bs(const char* s); virtual ~Bs() __asm__("fn_0"); };\n',):
  pass
 D('000461ec',R+F('0002b48c','void','void*, int')+F('00064498','void','void*')+'extern "C" __attribute__((noinline)) void stub_00043250(void*) { __asm__(""); }\nstruct Bs { Bs() __asm__("fn_0004b95c"); ~Bs() __asm__("fn_0004b3a4"); char p[372]; };\nstruct D : Bs { int a[5]; int b; };\nextern "C" void fn_000461ec(D* t) { Bs* q = new ((void*)t) Bs; }\n'.replace('new ((void*)t) Bs','t'),'.fn_000461ec',go=False)
 for g in ('extern "C" void* fn_00034a8c();\n','extern "C" u32 fn_00034a8c();\n'):
  D('003c7ca4',R+g+'inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nvoid operator delete(void* p, void* q) __asm__("fn_00bc39d0");\nstruct Q { Q(int) __asm__("fn_005458ac"); int x; };\nstruct T { char p[152]; Q* q; };\nextern "C" void fn_003c7ca4(T* t) { t->q = new ((void*)fn_00034a8c()) Q(76 << 16); }\n','.fn_003c7ca4')
 for r in ('u32 ','u8 '):
  D('0054ccd4',R+'extern "C" { int fn_005a6cfc(); u32 fn_0056fc44(void*, int); }\nextern "C" u32 __attribute__((noinline)) stub_0054bb50() { stub_any(); return 0; }\nstruct O { O(u32) __asm__("fn_00561e10"); ~O() __asm__("fn_0056f254"); char p[56]; };\nextern "C" u32 fn_0054ccd4() { O o(stub_0054bb50()); return fn_0056fc44(&o, fn_005a6cfc()); }\n','.fn_0054ccd4')
