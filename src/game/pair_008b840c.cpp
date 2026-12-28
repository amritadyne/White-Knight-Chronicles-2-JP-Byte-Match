#include "wkc2.h"
inline bool Bx(int v) { return v; } struct O { char p[4292]; int st; char q[40]; int k; }; struct F { u32 a:1; u32 b:31; bool on() const { return Bx(a); } bool off() const { return !Bx(a); } }; struct S { char p[36]; O* o; char q[172]; F f; }; struct G { char p[120]; void* w; }; extern "C" { extern G* g_008b840c_0; void fn_009285ac(void*); void fn_008ae720(O*, S*, int); }
extern "C" {
extern "C" int fn_008b840c(S* s) { if (s->o) { if (s->o->k == 0) { fn_008ae720(s->o, s, s->f.on() ? 4 : 3); return 1; } if (g_008b840c_0->w) fn_009285ac(g_008b840c_0->w); if (s->o->k == 2) s->o->k = 3; s->o->st = 4; } return 1; }
}
