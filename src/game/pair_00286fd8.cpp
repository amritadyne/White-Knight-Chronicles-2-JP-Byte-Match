#include "wkc2.h"
struct M; struct L; struct M; struct LH { L* v; }; extern "C" { int fn_00bc6350(LH*, const char*); void fn_00bc62f0(L*); void fn_00bc6120(L*, const char*, int); void fn_00bc6250(L*, int); void fn_00bc6210(L*, int, int); void fn_00bc6360(L*, M*); void fn_00bc6200(L*, float); void fn_00bc6340(LH*, int); void fn_00bc6330(LH*); }
static inline void si(L* v, const char* n, const int& x) { fn_00bc6120(v, n, -1); fn_00bc6250(v, x); fn_00bc6210(v, -3, 0); }
static inline void sp(L* v, const char* n, M* const& x) { fn_00bc6120(v, n, -1); fn_00bc6360(v, x); fn_00bc6210(v, -3, 0); }
static inline void sf(L* v, const char* n, const float& x) { fn_00bc6120(v, n, -1); fn_00bc6200(v, x); fn_00bc6210(v, -3, 0); }
struct N { char p[45445]; u8 b45445; }; struct C;
struct M { float f0, f4; char p1[52]; int k60; N* k64; void* k68; void* k72; char p2[2612]; u8 b2688; char p3[1163]; u8 b3852; char p4[348]; u8 b4201; char p5[2]; LH* k4204; };
struct C { M* m; LH* h; float f8, f12; char p1[12]; u32 k28[3]; u32 k40[3]; u32 k52[3]; u32 z; char p2[4]; int k72; char p3[788]; u8 b864; };
extern "C" static void __attribute__((noinline)) stub_00285f04(C* p0, const char* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
struct X { char p[52]; float f52; }; struct A { float f0; u8 b4; float f8; }; extern "C" u8 fn_0028bb30(void*, int);
extern "C" static X* __attribute__((noinline)) stub_00280248(N* p0, int p1) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_00280550(C* p0, u32* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static u8 __attribute__((noinline)) stub_002810c0(float p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_00285cbc(C* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00280490(M* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_002804d4(M* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_00286fd8(A* a, C* c) { M* m = c->m; X* x = stub_00280248(m->k64, m->k60); float f = 1.0f; if (!x) f = x->f52; if (c->b864) { a->b4 = 1; c->k72 = 0; } if (a->b4 && fn_0028bb30(m->k72, m->k60)) { stub_00285cbc(c); stub_00280490(m); stub_00285f04(c, "target_chara_select"); a->b4 = 0; stub_002804d4(m); } a->f8 -= c->f8; if (a->f8 <= 0.0f && stub_002810c0(f)) { if (fn_0028bb30(m->k72, m->k60)) { stub_00285cbc(c); c->k72 = 0; a->f8 = m->f4; stub_00285f04(c, "action_select"); if (c->k72 > 0) stub_00280550(c, c->k52); else a->b4 = 1; } m->b2688 = 0; } stub_00285f04(c, "battle_task"); if (!m->b3852) stub_00280550(c, c->k28); }
