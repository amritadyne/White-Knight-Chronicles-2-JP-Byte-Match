#include "wkc2.h"
extern "C" { int fn_0105af68(void*, void*, u64, int, u32, u64, const char*); void fn_00154344(); } struct S { char p[1088]; u64 t; }; union U { struct { u32 a; S* s; } x; u64 v; };
extern "C" {
extern "C" int fn_00154298(S* s, u32 k) { U u; u.x.s = s; u.x.a = k; return fn_0105af68(&s->t, (void*)fn_00154344, u.v, 1001, 16384, 0, "TrophyUnlockThread"); }
}
