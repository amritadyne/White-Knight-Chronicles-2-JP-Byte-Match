#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" float fn_0003fa18(void*);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct E { u16 q, f; char p[44]; vf4 v; }; struct T { E* e; u16 n; }; struct G { u32 i; int p[5]; T* t; E* cur() const { return i < t->n ? &t->e[i] : 0; } }; extern "C" G g_014dbe98;
extern "C" int fn_001bfa20(void* a) { E* e = g_014dbe98.cur(); if (!e) return 0; float f = fn_0003fa18(a); if (f > -0.0001f && f < 0.0001f) return 1; if (!(e->f & 4)) { e->v = (vf4){0.0f, 0.0f, 0.0f, 0.0f}; e->f |= 4; } ((float*)&e->v)[2] = f; return 1; }
