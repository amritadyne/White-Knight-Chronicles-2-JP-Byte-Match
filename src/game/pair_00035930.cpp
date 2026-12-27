#include "wkc2.h"
static char pad_00035930[16];
extern "C" { static char* __attribute__((used)) stub_anchor_00035930() { return pad_00035930; } }
struct Q { char p[182]; bool b; }; struct E { char p[188]; Q* q; char r[184]; int a; char t[16]; };
static E es[4];
extern "C" void fn_00035930(int i) { if (i == -1) return; if (!es[i].a) return; es[i].q->b = 1; }
