extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_00378d8c { char p[12]; X_00378d8c() __asm__("fn_00556538"); X_00378d8c(const X_00378d8c&); ~X_00378d8c() __asm__("fn_00556554"); };
struct G1a_00378d8c { char p[268]; void* v; };
struct G1b_00378d8c { char p[8]; G1a_00378d8c* a; };
struct G1t_00378d8c { char p[108]; G1b_00378d8c* q; };
extern G1t_00378d8c* G1;
struct G2t_00378d8c { void** p; };
extern G2t_00378d8c G2[1];
extern "C" { void* fn_00039e24(void*); void** fn_002e58d4(void*, void*, int); void** fn_002e59c8(void*, void*); void* fn_003a1cb0(void*); int fn_00189f14(void*); void* fn_0054bb50(); u8 fn_00563c90(void*, X_00378d8c*, u16); int fn_00558688(X_00378d8c*); void fn_0003b008(void*, int); }
extern "C" void fn_00378d8c(void* h, int n, void** p) { G2t_00378d8c* z = G2; void* t = G1->q->a->v; void* w = *z->p; void** q; if (n > 0) q = fn_002e58d4(w, fn_00039e24(*p), 0); else q = fn_002e59c8(w, fn_003a1cb0(t)); if (q) { u16 id = fn_00189f14(*q); if (!((u16)id)) { fn_0003b008(h, 0); return; } X_00378d8c x; if (fn_00563c90(fn_0054bb50(), &x, id)) { fn_0003b008(h, fn_00558688(&x)); return; } }  fn_0003b008(h, 0); }
// as .fn_00378d8c 00378d8c
