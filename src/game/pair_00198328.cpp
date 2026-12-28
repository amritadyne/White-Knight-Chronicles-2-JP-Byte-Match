#include "wkc2.h"
extern "C" struct R { u32 z[2]; char n[8]; }; struct E { u32 z[2]; R* r; char p[128]; }; struct S { u32 z[2]; E* e; int n; }; extern "C" int fn_0007c724(const char*, const char*); extern "C" { u32 fn_00198328(S* s, const char* k) { if (!k) return -1; E* e = s->e; int n = s->n; for (u32 i = 0; i != n; i++, e++) if (e->r && !fn_0007c724(k, e->r->n)) return i; return -1; } }
