#include "wkc2.h"
#include "wkc2_vmath.h"
#include "wkc2_ppu.h"
extern "C" float fn_0003fa18(void*);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { u16 q, f; char p[12]; vf4 v; char r[32]; }; struct T { E* e; u16 n; }; struct G { u32 i; int p[5]; T* t; E* cur() const { return i < t->n ? &t->e[i] : 0; } }; extern "C" G g_014dbe98;
extern "C" int fn_001bf958(void* a) { E* e = g_014dbe98.cur(); if (!e) return 0; float f = fn_0003fa18(a); float* v = (float*)&e->v; if (f > 0.9999f && f < 1.0001f) return 1; if (!(e->f & 1)) { e->f |= 1; e->v = vsplat(1.0f); } v[0] = f; v[1] = f; return 1; }
