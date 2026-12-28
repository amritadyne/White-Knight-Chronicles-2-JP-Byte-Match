#include "wkc2.h"
inline bool Bx(int v) { return v; }
struct E { bool a:1; u32 b:12; bool c:1; u32 d:18; char p[116]; }; extern "C" { struct E* fn_003f49ac(void*); struct G2 { char p[284]; void* m; }; struct G1 { char p[8]; G2* g; }; extern struct G { char p[108]; G1* g; }* g_003240e0_0; }
extern "C" {
extern "C" static inline bool chk(E* p) { for (E* e = p; e < p + 16; e++) if (Bx(e->a) && !Bx(e->c)) return false; return true; } int fn_003240e0(void) { return chk(fn_003f49ac(g_003240e0_0->g->g->m)); }
}
