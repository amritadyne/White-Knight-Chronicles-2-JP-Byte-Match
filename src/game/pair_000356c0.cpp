#include "wkc2.h"
struct Pp { char p[16]; u32 v; };
struct E { int z; Pp* p; char q[168]; struct { int k; u8 b, c; char r[2]; int d; } s; };
static char pad_000356c0[203968];
extern "C" { static char* __attribute__((used)) stub_anchor_000356c0() { return pad_000356c0; } }
static E es[16];
static inline E* el(int i) { return &es[i]; }

extern "C" void fn_000356c0(int i, int v) { es[i].s.k = v; }
