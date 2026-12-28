#include "wkc2.h"
extern "C" struct E { u32 z[2]; u8 n; char p[27]; E* nx; }; struct O { u32 a; E* e; u8 k; }; extern "C" u32 fn_00bc5d40(); extern "C" { E* fn_00215e10(void*, E* e, u32 n, u32 a, O* o) { u32 k = fn_00bc5d40() % n; E* p = e; for (u32 i = 0; i < k; i++) p = p->nx; o->a = a; o->k = 1; o->e = p; p->n++; return p; } }
