#include "wkc2.h" struct S_0; 
extern "C" struct S_0 { u32 z[2]; u32 q[16]; int n; }; struct S : S_0 { }; extern "C" { void fn_000e9958(S_0*, int); void fn_000e98e4(S_0*); void fn_000ec598(S* s, u32* o) { fn_000e9958(s, 0); if (s->n > 0) { u32 r = s->q[0]; s->n--; for (int i = 0; i < s->n; i++) s->q[i] = s->q[i + 1]; s->q[s->n] = 0; *o = r; } else *o = 0; fn_000e98e4(s); } }
