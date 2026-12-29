#include "wkc2.h"
struct AG { u32 a, b; }; struct TT; extern TT g_011aff30;
extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); u32 fn_000769b4(TT*, const char*, int, int, int, int); }
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
struct F56 { char p[32]; u32 k32; char q[14]; u16 k50; u32 z; }; struct OB { char p[82]; u16 k82; char q[19]; u8 k103; F56* f() { return (F56*)((char*)this + k82); } }; struct PO { OB* o; }; struct M { char p[16]; u32 k16, k20; u32 z[5]; PO* k44; u32 z2[7]; int k76; }; 
struct TM { M* m; }; extern TM g_014dcad8; struct I12 { u8 k0; u16 k2; u32 k4, k8; }; struct E { char p[36]; u32 off : 16, n : 14, lo : 2; I12* at(int i) { return (I12*)((char*)this + off) + i; } };
extern "C" static E* __attribute__((noinline)) stub_002301bc(M* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_00232ff4(AG* a, int n) { if (n <= 0) return 1; M* m = g_014dcad8.m; E* e = stub_002301bc(m); if (!e) return 1; I12* t = e->at(e->n); t->k0 = 2; t->k4 = hs(fn_00041bd0(a)); OB* o = m->k44->o; F56* f = o->f(); for (int i = 0; i != o->k103; i++, f++) { if (f->k32 == t->k4) { t->k2 = (char*)f - (char*)t; break; } } e->n++; m->k16++; return 0; }
