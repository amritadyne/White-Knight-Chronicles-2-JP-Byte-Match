#include "wkc2_ref.h"

struct OB { virtual ~OB() {} };
struct O : OB { O(int) __asm__("fn_002cec28"); virtual ~O() {} char p[12]; };
extern "C" { void* fn_002aeebc(void*); void* fn_002bde9c(void*); void fn_002c1edc(void*, void*, O*); u8 fn_002cec88(O*); int fn_002cec80(O*); int fn_002beacc(u16, void*, void*); }
struct Gt { char p[8]; void* q; };
extern Gt* G_t;
extern "C" int fn_00159ab8(void*, void* v, s16* u) { *u = -1; if (!G_t->q) return 1; char* p = (char*)fn_002aeebc(G_t->q); if (!p) return 1; { O o(0); fn_002c1edc(p, v, &o); if (fn_002cec88(&o)) { int k = fn_002cec80(&o); *u = fn_002beacc(k, fn_002bde9c(p), p + 272); return 1; } } return 1; }
// as .fn_00159ab8 00159ab8
