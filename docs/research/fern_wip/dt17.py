from dt1 import *
R='#include "wkc2_ref.h"\n\n'; D1='._ZN1DD1Ev'; D0='._ZN1DD0Ev'
F=lambda a,r,ar,t='':f'extern "C" {r} fn_{a}({ar}){t};\n'
G='extern void* G_h;\n'
if __name__=='__main__':
 D('0051954c',R+F('00519448','void','void*')+'struct Z : RefBase { virtual ~Z(); };\nstruct D { virtual ~D(); RefBase z; };\nD::~D() { fn_00519448(this); }\n',D0)
 D('000c39b0',R+G+F('00bc4790','void','void*, void*')+'struct T { int a; void* p; };\nextern "C" void fn_000c39b0(T* t) { if (t->p) { Res r(t->p); fn_00bc4790(G_h, r.p); } }\n','.fn_000c39b0')
 D('0003769c',R+F('00032870','void','void*')+F('0105b1c8','void','void*')+'struct Rt { virtual ~Rt() {} };\nstruct D : Rt { void* m; int x; virtual ~D(); };\nD::~D() { if (m) { fn_00032870(m); m = 0; fn_0105b1c8(&x); } }\n',D0)
 D('000c54cc',R+F('00bc4800','void*','void*, const char*')+'struct T { char p[24]; void* h; };\nextern "C" void* fn_000c54cc(T* t, const char* s) { Res r(t->h); return fn_00bc4800(r.p, s); }\n','.fn_000c54cc')
 D('000c5c44',R+'struct D { char p[12]; Ref<1> r; ~D(); };\nD::~D() {}\n',D1)
 D('004d3d24',R+'struct M { char p[56]; Res r; };\nstruct T { char p[48]; M* m; };\nextern "C" void fn_004d3d24(T* t, const Res& x) { t->m->r = Res(x); }\n','.fn_004d3d24')
 for b in ('void* q = t->a[t->n]; if (q) { Res r(q); fn_00bc4790(G_h, r.p); t->n++; }','if (t->a[t->n]) { Res r(t->a[t->n]); fn_00bc4790(G_h, r.p); t->n++; }'):
  D('000cbfdc',R+G+F('00bc4790','void','void*, void*')+'struct T { char p[304]; void* a[4]; u32 n; };\nextern "C" void fn_000cbfdc(T* t) { if (t->n > 1) return; '+b+' }\n','.fn_000cbfdc')
 D('004ce1ec',R+F('00bc3790','void*','u32, u32')+'struct U { char p[72]; Res r; };\nstruct T { char p[3288]; u32 h; };\nextern "C" void fn_004ce1ec(T* t, U* u, u32 k) { u->r = Res(fn_00bc3790(t->h, k)); }\n','.fn_004ce1ec')
 D('000c5b64',R+F('000c4d54','void','void*')+'struct D { int p[2]; int a; Ref<1> r; int b; D(); };\nD::D() : a(0), b(0) { fn_000c4d54(this); }\n','._ZN1DC1Ev')
 D('00bf4764',R+'struct D { Ref<2> r; ~D(); };\nD::~D() {}\n',D1)
 for a,sy in (('00bf39ec',D1),('00bf38f4',D0)):
  D(a,R+BS('00032ff0','char q[48]; ')+'struct D : Bs { Ref<1> r; virtual ~D(); };\nD::~D() {}\n',sy)
 D('0068eb58',R+'struct D { virtual ~D(); char q[148]; Ref<2> r; };\nD::~D() {}\n','._ZN1DD2Ev')
 D('004d9210',R+F('000c3668','void','void*')+F('000c54cc','void*','void*, const char*')+'struct C_ { char p[100]; void* m; };\nextern C_* G_c;\nextern const char S_n[];\nstruct T { char p[252]; Res r; };\nextern "C" void fn_004d9210(T* t) { fn_000c3668(t); t->r = Res(fn_000c54cc(G_c->m, S_n)); }\n','.fn_004d9210')
 D('00311690',R+G+F('00bc4790','void','void*, void*')+'struct T { char p[1012]; u32 n; char q[16]; void* a[8]; };\nextern "C" void fn_00311690(T* t) { for (u32 i = 0; i < t->n; i++) { Res r(t->a[i]); fn_00bc4790(G_h, r.p); } }\n','.fn_00311690')
 D('004d2124',R+'struct Bs { Bs() __asm__("fn_000c3844"); virtual ~Bs() __asm__("fn_000c3960"); int x; };\nstruct M1 { char p[3184]; M1() __asm__("fn_004d090c"); ~M1() __asm__("fn_004d0e3c"); };\nstruct M2 { char p[32]; M2() __asm__("fn_004d08c8"); };\nstruct D : Bs { Res a, b; char z[16]; M1 m; M2 n; D(); virtual ~D(); };\nD::D() {}\n','._ZN1DC1Ev')
 OW=F('00bc37f0','void','void*')+'struct Own { void* p; void free() { if (p) { fn_00bc3750(p); p = 0; } } Own(const Own& o) { p = o.p; if (p) fn_00bc37f0(p); } ~Own() { free(); } Own& operator=(const Own& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37f0(p); } return *this; } };\nstruct Item { u32 k; Own o; Item(u32 a, const Own& b) : k(a), o(b) {} };\n'
 D('00bd7500',R+OW+'struct T { char p[12]; Item i; };\nextern "C" void fn_00bd7500(T* t, const Own& o, u32 k) { t->i = Item(k, o); }\n','.fn_00bd7500')
