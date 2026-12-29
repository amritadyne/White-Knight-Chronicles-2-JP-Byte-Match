#include "wkc2.h"
struct Sv { u32 t, v; };
extern "C" int fn_00041b4c(Sv*);
extern "C" float fn_00041b94(Sv*);
extern "C" const char* fn_00041bd0(Sv*);
struct M; struct K40; struct EE { char p[40]; K40* k40; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; struct S; extern S* g_014fab20; struct X { char p[12]; void* k12; void* k16; char q[12]; u32 z:25, f6:1, f5:1, z2:2, f2:1, z3:2; u16 h36; };
extern "C" M* fn_004941ac(K40*);
extern "C" void* fn_000331dc(M*, void*, int);
extern "C" void* fn_00033138(M*, void*, int);
extern "C" static X* __attribute__((noinline)) stub_00468b64(S* p0, void* p1, int p2) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" bool fn_00468c74(Sv* a) { int id = fn_00041b4c(a++); int b = fn_00041b4c(a++); int c = fn_00041b4c(a++); int d = fn_00041b4c(a++); int e = fn_00041b4c(a++); int f = fn_00041b4c(a); EE* ee = g_014a54b8->k108->k8; X* x = stub_00468b64(g_014fab20, (void*)id, 1); if (!x) return false; x->k12 = (void*)b; x->k16 = (void*)c; x->h36 = d; x->f2 = 1; x->f6 = e != 0; x->f5 = f != 0; M* m = fn_004941ac(ee->k40); x->k12 = 0; if (b) x->k12 = fn_000331dc(m, (void*)b, 1); x->k16 = 0; if (c) x->k16 = fn_00033138(m, (void*)c, 1); return true; }
