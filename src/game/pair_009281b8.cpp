#include "wkc2.h"
struct L3 { u32 a, b, c; }; struct S { char p[272]; char m[4008]; int st; u32 z; void* o; char q[16]; u32 t[3]; }; extern "C" { void fn_00bc8a20(void*); L3 fn_00bc8a30(int); void fn_00c45ec4(void*, L3, void*); void fn_00bc8a40(void*); void fn_00bc8a50(u32); }
extern "C" {
extern "C" int fn_009281b8(S* s) { if (s->st == 1) for (int i = 0; i < 3; i++) { fn_00bc8a50(s->t[i]); s->t[i] = -1; } fn_00bc8a20(s); if (s->o) { fn_00c45ec4(s->o, fn_00bc8a30(14), s->o); s->o = 0; } fn_00bc8a40(s->m); return 0; }
}
