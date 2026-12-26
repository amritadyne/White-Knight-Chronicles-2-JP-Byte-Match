extern "C" void stub_any();
#include "wkc2.h"
struct T_00ae44f8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual u32 v10(); char* b; u32 z[2]; u32 o; u32 z2[8]; u32 q; u32 z3; u32 pos; };
extern "C" void fn_00bc8580(void*, const void*, u32);
u32 f_00ae44f8(T_00ae44f8* t, void* d, u32 n) { u32 s = t->v10(); if (s == 0 || s <= t->pos) return 0; u32 k = s - t->pos; if (k > n) k = n; fn_00bc8580(d, t->b + t->o + (t->q + t->pos), k); t->pos += k; return k; }
// as ._Z10f_00ae44f8P10T_00ae44f8Pvj 00ae44f8
