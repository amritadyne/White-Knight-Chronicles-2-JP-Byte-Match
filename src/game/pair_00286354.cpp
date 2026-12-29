#include "wkc2.h"
struct M; struct L; struct M; struct LH { L* v; }; extern "C" { int fn_00bc6350(LH*, const char*); void fn_00bc62f0(L*); void fn_00bc6120(L*, const char*, int); void fn_00bc6250(L*, int); void fn_00bc6210(L*, int, int); void fn_00bc6360(L*, M*); void fn_00bc6200(L*, float); void fn_00bc6340(LH*, int); void fn_00bc6330(LH*); }
static inline void si(L* v, const char* n, const int& x) { fn_00bc6120(v, n, -1); fn_00bc6250(v, x); fn_00bc6210(v, -3, 0); }
static inline void sp(L* v, const char* n, M* const& x) { fn_00bc6120(v, n, -1); fn_00bc6360(v, x); fn_00bc6210(v, -3, 0); }
static inline void sf(L* v, const char* n, const float& x) { fn_00bc6120(v, n, -1); fn_00bc6200(v, x); fn_00bc6210(v, -3, 0); }
struct N { char p[45445]; u8 b45445; }; struct C;
struct M { float f0, f4; char p1[52]; int k60; N* k64; void* k68; void* k72; char p2[2612]; u8 b2688; char p3[1163]; u8 b3852; char p4[348]; u8 b4201; char p5[2]; LH* k4204; };
struct C { M* m; LH* h; float f8, f12; char p1[12]; u32 k28[3]; u32 k40[3]; u32 k52[3]; u32 z; char p2[4]; int k72; char p3[788]; u8 b864; };
extern "C" static L* __attribute__((noinline)) stub_00285dd4(LH* p0, const char* p1) { L* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_00285d80(LH* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00285d30(LH* p0) { __asm__ volatile ("" : : "r"(p0)); }
struct Cm { int k0, k4, k8, k12; u8 b16; }; struct X; extern "C" { X* fn_002913d4(void*, u32); void fn_002911e8(X*, u32); void fn_00291238(X*, u32); }
extern "C" void fn_00286354(M* m, Cm* e) { if (e->k4 == m->k60) { X* x = fn_002913d4(m->k68, m->k60); if (x) fn_002911e8(x, e->k0); if (!e->b16 && x) fn_00291238(x, e->k0); } if (m->k4204) { L* v = stub_00285dd4(m->k4204, "btlcmd_event"); if (v) { fn_00bc62f0(v); si(v, "idActor", e->k0); si(v, "idTarget", e->k4); si(v, "idCmd", e->k8); si(v, "bitBldCmd", e->k12); stub_00285d80(m->k4204); stub_00285d30(m->k4204); } } }
