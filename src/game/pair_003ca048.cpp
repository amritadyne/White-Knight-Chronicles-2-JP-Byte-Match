#include "wkc2.h"
inline bool Bx(u8 v) { return v; }
struct U { char p[172]; int id; u32 t[2]; u32 a : 16; u32 f : 1; u32 b : 15; }; struct R { U* u; void* v[2]; u16 n; };
extern "C" static u32 __attribute__((noinline)) stub_003c9d40(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static U* __attribute__((noinline)) stub_003c9d04(void* p0, u16 p1) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void* __attribute__((noinline)) stub_003c9ca0(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" { int fn_003ca048(void* s, int id, R* r) { if (!r || id == -1) return 0; int n = 0; for (u32 i = 0; i < stub_003c9d40(s); i++) { U* u = stub_003c9d04(s, i); if (u && u->id == id && Bx(u->f)) { r->u = u; n = 1; for (int j = 0; j < 2; j++) { if (u->t[j]) { void* v = stub_003c9ca0(s, (void*)u->t[j]); if (v) { r->v[j] = v; n++; } } }  break; } } r->n = n; return 1; } }