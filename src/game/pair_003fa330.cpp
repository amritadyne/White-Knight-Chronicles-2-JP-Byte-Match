#include "wkc2.h"
struct O { char p[12]; int k[4]; char q[108]; int t[32]; }; struct S { u32 z; O* o; }; 
extern "C" {
extern "C" u16 fn_003fa330(S* s, int b) { O* o = s->o; u16 n = 0; for (int i = 0; i < 4; i++) if (o->k[i]) n++; if (b) for (int i = 0; i < 32; i++) if (o->t[i]) n++; return n; }
}
