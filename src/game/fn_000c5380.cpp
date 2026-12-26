#include "wkc2.h"
#include "wkc2_ref.h"
struct Tm { u32 a; char q[12]; } __attribute__((aligned(16)));
extern "C" void stub_any();
extern "C" void* fn_00bc4800(void*, const char*);
extern "C" Tm fn_00bc4760(void*);
extern "C" void* fn_00bc4770(void*, u32*, int);
struct A { char p[24]; Res t; };
extern "C" void* fn_000c5380(A* t, const char* n) { void* p; { Res r(t->t); p = fn_00bc4800(r.p, n); } if (p == 0) return 0; Tm m = fn_00bc4760(p); u32 v = m.a; return fn_00bc4770(p, &v, 0); }
