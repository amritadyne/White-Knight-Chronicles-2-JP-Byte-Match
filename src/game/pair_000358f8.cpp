#include "wkc2.h"
struct Pp { char p[16]; u32 v; };
struct E { int z; Pp* p; char q[168]; struct { int k; u8 b, c; char r[2]; int d; } s; };
static char pad_000358f8[203968];
extern "C" { static char* __attribute__((used)) stub_anchor_000358f8() { return pad_000358f8; } }
static E es[16];
static inline E* el(int i) { return &es[i]; }

extern "C" u32 fn_000358f8(int a, int b) { if (a == -1 || b == -1) return -1; return es[b].p->v; }
