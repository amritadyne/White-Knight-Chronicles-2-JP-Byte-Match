#include "wkc2.h"
#include "wkc2.h"
struct O1 { char z[48]; u64 k : 4; u64 z1 : 60; }; struct O { O1* p; }; struct V { int z[2]; O* o; }; struct G { int z; char a[12], b[12], c[12]; }; extern G g_014dc198; typedef u8 (*F)(V*); extern "C" F fn_00076ee8(char*, u8);
extern "C" int fn_001c9cbc(V* v, u8 k) { char* h; if (v->o) { if (v->o->p->k == 2) h = (char*)((u32)&g_014dc198 + 16); else h = (char*)((u32)&g_014dc198 + 4); } else h = (char*)((u32)&g_014dc198 + 28); F f = fn_00076ee8(h, k); if (f) return f(v); return 1; }
