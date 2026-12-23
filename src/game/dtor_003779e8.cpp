extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_003779e8 { char p[12]; X_003779e8() __asm__("fn_00556538"); X_003779e8(const X_003779e8&); ~X_003779e8() __asm__("fn_00556554"); };
struct G1a_003779e8 { char p[268]; void* v; };
struct G1b_003779e8 { char p[8]; G1a_003779e8* a; };
struct G1t_003779e8 { char p[108]; G1b_003779e8* q; };
extern G1t_003779e8* G1;
struct G2t_003779e8 { void** p; };
extern G2t_003779e8 G2[1];
extern "C" { void* fn_00039e24(void*); void** fn_002e58d4(void*, void*, int); void** fn_002e59c8(void*, void*); void* fn_003a1cb0(void*); int fn_00189f14(void*); void* fn_0054bb50(); u8 fn_00563c90(void*, X_003779e8*, u16); int fn_00558894(X_003779e8*); void fn_0003b008(void*, int); }
extern "C" void fn_003779e8(void* h, int n, void** p) { G2t_003779e8* z = G2; void* t = G1->q->a->v; void* w = *z->p; void** q; if (n > 0) q = fn_002e58d4(w, fn_00039e24(*p), 0); else q = fn_002e59c8(w, fn_003a1cb0(t)); if (q) { u16 id = fn_00189f14(*q); if (!((u16)id)) { fn_0003b008(h, 0); return; } X_003779e8 x; if (fn_00563c90(fn_0054bb50(), &x, id)) { fn_0003b008(h, fn_00558894(&x)); return; } }  fn_0003b008(h, 0); }
// as .fn_003779e8 003779e8
