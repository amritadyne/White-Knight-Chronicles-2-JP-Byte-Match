#include "wkc2_ref.h"

struct OB_00159ab8 { virtual ~OB_00159ab8() {} };
struct O_00159ab8 : OB_00159ab8 { O_00159ab8(int) __asm__("fn_002cec28"); virtual ~O_00159ab8() {} char p[12]; };
extern "C" { void* fn_002aeebc(void*); void* fn_002bde9c(void*); void fn_002c1edc(void*, void*, O_00159ab8*); u8 fn_002cec88(O_00159ab8*); int fn_002cec80(O_00159ab8*); int fn_002beacc(u16, void*, void*); }
struct Gt_00159ab8 { char p[8]; void* q; };
extern Gt_00159ab8* G_t;
extern "C" int fn_00159ab8(void*, void* v, s16* u) { *u = -1; if (!G_t->q) return 1; char* p = (char*)fn_002aeebc(G_t->q); if (!p) return 1; { O_00159ab8 o(0); fn_002c1edc(p, v, &o); if (fn_002cec88(&o)) { int k = fn_002cec80(&o); *u = fn_002beacc(k, fn_002bde9c(p), p + 272); return 1; } } return 1; }
// as .fn_00159ab8 00159ab8
