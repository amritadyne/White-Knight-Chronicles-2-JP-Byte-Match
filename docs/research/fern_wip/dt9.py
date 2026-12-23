from dt1 import *
D1='._ZN1DD1Ev'
RES=EX('00bc37a0')+EX('00bc3740')+'struct Res { void* p; Res() { p = 0; } Res(void* q) { p = q; if (p) fn_00bc37a0(p); } Res(const Res& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Res() { free(); } Res& operator=(const Res& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };\n'
R12=EX('00bc3750')+'static inline void dec(volatile int* n) { --*n; }\nstatic inline void inc(volatile int* n) { ++*n; }\nstatic inline int get(volatile int* n) { return *n; }\nstruct Arr { void* p; ~Arr() { if (p) { fn_00bc3750(p); p = 0; } } };\nstruct It { int k; Arr a; };\nextern "C" void fn_000f3500(void*, void*, u32);\n'
BK=lambda n,sz:f'struct Bk {{ int n; It e[{n}]; void operator delete(void* p) {{ fn_000f3500(0, p, {sz}); }} }};\nstruct Ref {{ Bk* p; void free() {{ if (p) {{ dec(&p->n); if (get(&p->n) == 0) delete p; p = 0; }} }} ~Ref() {{ free(); }} Ref& operator=(const Ref& o) {{ if (this != &o) {{ free(); p = o.p; if (p) {{ inc(&p->n); get(&p->n); }} }} return *this; }} }};\n'
if __name__=='__main__':
  for a,off in (('004d45d0',48),):
    D(a,RES+f'struct T {{ char p[{off}]; Res r; void set(void* h); }};\nvoid T::set(void* h) {{ r = Res(h); }}\n','._ZN1T3setEPv')
  D('004d0d60',RES+BS('000c3960','char q[8]; ')+'struct D : Bs { Res a, b; virtual ~D(); };\nD::~D() {}\n','._ZN1DD1Ev')
  for a,n,b,e in (('00528a0c',128,'00528a04','00528a08'),('005ca4cc',32,'005ca4c4','005ca4c8')):
   for t in ('',' throw()'):
    D(a,EX(b)+f'struct E {{ char p[8]; ~E(){t} __asm__("fn_{e}"); }};\nstruct D {{ E e[{n}]; ~D(); }};\nD::~D() {{ fn_{b}(this); }}\n',D1)
  D('0052f048',R12+BK(1,12)+'struct D { Ref r; ~D(); };\nD::~D() {}\n',D1)
  D('00208dd8',EX('00bf44cc')+EX('00032f00')+'struct I { void* p; void rel() { fn_00032f00(p); } };\nstruct E { I* p; void reset() { if (p) { p->rel(); p = 0; } } ~E() { reset(); } };\nstruct D { E a; int z; int y; E b; ~D(); };\nD::~D() { fn_00bf44cc(this); z = 0; }\n',D1)
  D('000de910',EX('0002b48c','void*, int')+EX('000de614')+EX('00bc3740')+'struct Res { void* p; Res() { p = 0; } ~Res() { if (p) { fn_00bc3740(p); p = 0; } } };\nstruct D { Res r; char p[72]; char m[8]; D(); };\nD::D() { fn_0002b48c(m, 2); fn_000de614(this); }\n','._ZN1DC1Ev')
  D('000461ec',EX('0002b48c','void*, int')+EX('0004b95c')+EX('00064498')+EX('00043250')+'struct Bs { char p[372]; ~Bs() __asm__("fn_0004b3a4"); };\nstruct D : Bs { char a[20]; char b[8]; D(); };\nD::D() { }\n','._ZN1DC1Ev',False)
  D('00647664',EX('006475e0')+EX('00bc2f10','void*, const char*, int')+'extern const char S_g[];\nstruct Rt { virtual ~Rt() {} };\nstruct D : Rt { char s[2264]; D(); virtual ~D(); };\nD::D() { fn_00bc2f10(s, S_g, 32); s[31] = 0; s[2263] = 0; fn_006475e0(this); }\n','._ZN1DC1Ev')
  D('005a7bd0','struct V { char p[12]; V(void*, u16) __asm__("fn_00563dcc"); ~V() __asm__("fn_00556554"); };\nextern "C" void* fn_005a5b9c();\nextern "C" float fn_005a79fc(const V*, const V*);\nextern "C" float fn_005a7bd0(u16 a, u16 b) { void* m = fn_005a5b9c(); V x(m, a); V y(m, b); return fn_005a79fc(&x, &y); }\n','.fn_005a7bd0')
  D('001f536c',R12+BK(1,12)+'extern int G_x;\nextern "C" void fn_00bfe980(void*, u32, u32, u32, Ref*, void*, int);\nextern "C" void* fn_001f536c(void* t, u32 a, u32 b, u32 c) { Ref r; r.p = 0; fn_00bfe980(t, a, b, c, &r, &G_x, 0); return t; }\n','.fn_001f536c')
  D('000cd308',R12+BK(2,20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; b = j; a = k; }\n','._ZN1T3setERK3Refii')
