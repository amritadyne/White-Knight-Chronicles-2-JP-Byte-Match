#include "wkc2.h"
struct Pp { char p[16]; u32 v; };
struct E { int z; Pp* p; char q[168]; struct { int k; u8 b, c; char r[2]; int d; } s; };
static char pad_00035624[203968];
extern "C" { static char* __attribute__((used)) stub_anchor_00035624() { return pad_00035624; } }
static E es[16];
static inline E* el(int i) { return &es[i]; }

extern "C" void fn_00035624(int i) { if (i == -1) return; if (es[i].s.b == 1) es[i].s.b = 2; }
