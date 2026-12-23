from dt1 import *
for i,(b,m) in enumerate([('if (b and a) fn_00bc3490(b, a); a = 0; b = 0;',''),('if (b != 0) if (a != 0) fn_00bc3490(b, a); a = 0; b = 0;',''),('rel(b, a); a = 0; b = 0;','static void rel(void* y, void* x) { if (y and x) fn_00bc3490(y, x); }'),('rel(a, b); a = 0; b = 0;','static void rel(void* x, void* y) { if (y == 0 or x == 0) return; fn_00bc3490(y, x); }'),('close();','void close() { if (b and a) fn_00bc3490(b, a); a = 0; b = 0; }'),('close();','bool ok() const { return b != 0 and a != 0; } void close() { if (ok()) fn_00bc3490(b, a); a = 0; b = 0; }')]):
  for ty in ('u32','void*'):
    D('00689d64',EX('00bc3490','void*, void*')+f'struct S_ {{ {m} void* a; void* b; ~S_() {{ {b} }} }};\nstruct Bs {{ virtual ~Bs() {{}} char q[132]; }};\nstruct D : Bs {{ S_ s; virtual ~D(); }};\nD::~D() {{}}\n'.replace('void* a; void* b; ~',f'{ty} a; {ty} b; ~').replace('(b, a);','((void*)b, (void*)a);').replace('rel((void*)b, (void*)a)','rel((void*)b, (void*)a)') if ty=='u32' else EX('00bc3490','void*, void*')+f'struct S_ {{ {m} void* a; void* b; ~S_() {{ {b} }} }};\nstruct Bs {{ virtual ~Bs() {{}} char q[132]; }};\nstruct D : Bs {{ S_ s; virtual ~D(); }};\nD::~D() {{}}\n')
for d in ('~E() { fn_0080e9cc(this); }','void f() { fn_0080e9cc(this); } ~E() { f(); }'):
  D('008087f0',EX('0080e9cc')+EX('00805ecc')+'struct E { char p[24]; '+d+' };\nstruct Bs { virtual ~Bs() {} char q[11436]; };\nstruct D : Bs { E e[32]; virtual ~D(); };\nD::~D() { fn_00805ecc(this); }\n')
PT=EX('00bc3740')+'struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };\n'
VEC=lambda sz,fn:f'struct E_ {{ char p[{sz}]; ~E_() __asm__("fn_{fn}"); }};\n'
C='''struct Vec { E_* a; int n, b, c; ~Vec() { ND } void clear() { E_* p = a; if (p) { for (int k = n; k; k--, p++) p->~E_(); } a = 0; n = 0; b = 0; c = 0; } };
'''
for a,off,sz,ce in (('00beb3e4',40,160,'0018af00'),('00beb5ec',8,140,'0018ae24')):
    pass
D('000dab80',PT+'struct M8 { char p[32]; ~M8() __asm__("fn_000d90b8"); };\n'+BS('000c3960','char q[4]; ')+'struct D : Bs { M8 m; Ptr a, b; virtual ~D(); };\nD::~D() {}\n')
D('0050a58c','struct A1 { char p[4]; ~A1() __asm__("fn_004dfdfc"); };\nstruct A2 { char p[164]; ~A2() __asm__("fn_004e2f60"); };\nstruct A3 { char p[992]; ~A3() __asm__("fn_0050bf68"); };\nextern "C" void fn_000bf800(void*);\nstruct Q { ~Q() __asm__("fn_000bf80c"); };\nstruct N : Q { virtual ~N() { fn_000bf800(this); } char q[280]; };\nstruct D { virtual ~D(); N n; A3 c; A2 b; A1 a; };\nD::~D() {}\n')
R20='static inline void dec(volatile int* n) { --*n; }\nstatic inline int get(volatile int* n) { return *n; }\nstruct It { int k; void* p; ~It() { if (p) { fn_00bc3750(p); p = 0; } } };\nextern "C" void fn_000f3500(void*, void*, u32);\nstruct Bk { int n; It e[2]; void operator delete(void* p) { fn_000f3500(0, p, 20); } };\nstruct Ref { Bk* p; ~Ref() { if (p) { dec(&p->n); if (get(&p->n) == 0) delete p; p = 0; } } };\n'
D('004d04cc',EX('00bc3750')+R20+BS('000c3960','char q[56]; ')+'struct D : Bs { Ref r; virtual ~D(); };\nD::~D() {}\n')
D('0069030c',EX('00bc3750')+R20+'struct Bs { virtual ~Bs(); char q[148]; };\nstruct D { virtual ~D(); char q[148]; Ref r; };\nD::~D() {}\n')
D('00c27b24',PT+BS('000c3960','char q[68]; ')+'struct D : Bs { Ptr a, b, c; virtual ~D(); };\nD::~D() {}\n')
D('00c2a454',PT+BS('000c3960','char q[4]; ')+'struct D : Bs { Ptr a, b, c; virtual ~D(); };\nD::~D() {}\n')
D('004d0f18',PT+'struct M1 { char p[3184]; ~M1() __asm__("fn_004d0e3c"); };\nstruct M2 { char p[32]; ~M2() __asm__("fn_004d0d60"); };\n'+BS('000c3960','char q[4]; ')+'struct D : Bs { Ptr a, b; char z[16]; M1 m; M2 n; virtual ~D(); };\nD::~D() {}\n')
D('002019e4',EX('00201 6f8'.replace(' ',''))+EX('00032f00')+'struct I { void* p; };\nstruct E { I* p; ~E() { if (p) { fn_00032f00(p->p); p = 0; } } };\n'+BS('00032ff0','char q[92]; ')+'struct D : Bs { E e[16]; virtual ~D(); };\nD::~D() { fn_002016f8(this); }\n')
