#include "wkc2.h"
struct T { char p[264]; u32 h; char q[28]; void* o; }; struct R { int a, b; T* q; }; struct G { char p[108]; R* r; }; extern "C" { extern G* g_014a54b8; bool fn_00415e58(void*); float fn_00419e98(void*); bool fn_003df308(u32, u32); }
extern "C" void fn_00322734(u32* p) { T* t = g_014a54b8->r->q; void* o = t->o; if (fn_00415e58(o)) *p = (u32)(fn_00419e98(o) * (float)*p); if (fn_003df308(t->h, 3745292059u)) *p = (u32)((float)*p * 1.2f); }
