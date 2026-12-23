from dt1 import *
PT=EX('00bc3740')+'struct Ptr { void* p; ~Ptr() { if (p) { fn_00bc3740(p); p = 0; } } };\n'
for a,n in (('004d285c',3088),('004d2948',8)):
    D(a,PT+BS('000c3960',f'char q[{n}]; ')+'struct D : Bs { Ptr a, b; virtual ~D(); };\nD::~D() {}\n')
D('00c3b2f4','struct Obj { virtual ~Obj(); int n; };\nstatic inline void dec(volatile int* n) { --*n; }\nstatic inline int get(volatile int* n) { return *n; }\nstruct Ref { Obj* p; ~Ref() { if (p) { dec(&p->n); if (get(&p->n) == 0) delete p; p = 0; } } };\n'+BS('000c3960','char q[20]; ')+'struct D : Bs { Ref r; virtual ~D(); };\nD::~D() {}\n')
D('00689d64',EX('00bc3490','void*, void*')+'struct S_ { void* a; void* b; ~S_() { free(a); } void free(void* x) { if (b and x) fn_00bc3490(b, x); a = 0; b = 0; } };\nstruct Bs { virtual ~Bs() {} char q[132]; };\nstruct D : Bs { S_ s; virtual ~D(); };\nD::~D() {}\n')
D('007e262c','struct E1 { char p[1]; ~E1() __asm__("fn_007e2980"); };\nstruct E2 { char p[88]; ~E2() __asm__("fn_007e291c"); };\nstruct Bs { virtual ~Bs() {} char q[440]; };\nstruct D : Bs { E2 a[4]; E1 b[4]; virtual ~D(); };\nD::~D() {}\n')
D('008087f0',EX('00805ecc')+'struct E { char p[24]; ~E() __asm__("fn_0080e9cc"); };\nstruct Bs { virtual ~Bs() {} char q[11436]; };\nstruct D : Bs { E e[32]; virtual ~D(); };\nD::~D() { fn_00805ecc(this); }\n')
D('003897a4',EX('0037ea3c')+EX('000368d4','void*, int')+'struct E { char p[36]; ~E() { fn_000368d4(this, 1); } };\nstruct D { virtual ~D(); char q[384]; E e[64]; };\nD::~D() { fn_0037ea3c(this); }\n')
D('00c221ac',EX('000368d4','void*, int')+'struct E { char p[36]; ~E() { fn_000368d4(this, 1); } };\nstruct Rt { virtual ~Rt() {} };\nstruct N : Rt { virtual ~N() {} char q[104]; };\nstruct Bs { virtual ~Bs() {} char q[12]; };\nstruct D : Bs { N n; E e; virtual ~D(); };\nD::~D() {}\n')
D('00220c10','struct M { char p[36]; ~M() __asm__("fn_000330c8"); };\n'+EX('000bf800')+'struct Q { ~Q() __asm__("fn_000bf80c"); };\nstruct N : Q { virtual ~N() { fn_000bf800(this); } char q[124552]; };\nstruct D { virtual ~D(); int x; N n; M m; };\nD::~D() {}\n')
