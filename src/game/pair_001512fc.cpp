#include "wkc2.h"
#include "wkc2.h"
struct S { int z; int k; char z1[180]; char q[48]; void* h; int z2[2]; volatile int st; }; extern "C" { void fn_0002b6e0(int); void fn_0105a1a8(void*, void*); void fn_0105a0e8(void*); }
extern "C" void fn_001512fc(S* s) { if (s->st == 1) { fn_0002b6e0(0); s->st = 13; } else if (s->st == 2) { if (s->k == 3) fn_0105a0e8(s->h); else { fn_0105a1a8(s->h, s->q); s->st = 13; } } }
