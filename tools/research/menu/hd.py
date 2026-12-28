exec(open('/tmp/claude-0/ffv.py').read())
HB='''extern "C" { void fn_00bc3740(void*); void fn_00bc3750(void*); void fn_000f3500(int, void*, int); }
struct Ha { void* h; ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct Hb { void* h; ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Ob { virtual void z(); virtual void del(); volatile int n; };
static inline int dec(volatile int* p) { --*p; return *p; }
struct Rd { Ob* p; ~Rd() { if (p) { if (dec(&p->n) == 0) p->del(); p = 0; } } };
struct Se { u32 a; Hb h; };
struct Sa { volatile int n; Se e[2]; void operator delete(void* q, __SIZE_TYPE__ k) { fn_000f3500(0, q, k); } };
struct Rs { Sa* p; ~Rs() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } };
'''
DS='\nD_@A::~D_@A() { }\n// as ._ZN10D_@AD1Ev @A\n// as ._ZN10D_@AD2Ev @A\n'
EX='-O2 -fexceptions'
