#include "wkc2.h"
struct E { int z[3]; int y; char q[144]; int x; char q2[16]; u8 b, c; char r[6]; };
static char pad_0003567c[203968];
extern "C" { static char* __attribute__((used)) stub_anchor_0003567c() { return pad_0003567c; } }
static E es[16];
extern "C" void fn_0003567c(int i, int a, int b) { if (es[i].c != 1) return; es[i].y = a; es[i].x = b; }
