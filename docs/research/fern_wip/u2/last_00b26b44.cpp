#include "wkc2.h"
#define TR __asm__ volatile ("tw 31,1,1");
extern "C" void fn_00b2ac1c(void*, u32);
union Ky { struct { u16 i; u16 g; }; u32 w; };
struct Xx { u32 a[192]; void ps(u32 k) { fn_00b2ac1c(this, k); } }; struct Nd { u8 z; u8 fl; u16 g; u32 y[5]; u32 id; u32 w[3]; }; struct Pl { u32 a, b; Xx x; Nd e[128]; Nd* at2(u16 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at3(u32 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at(Ky k) { Nd* r = 0; if (k.i <= 127) r = &e[k.i]; return r; } }; struct Hh { Pl* p; };
void f(Pl** pp, Ky k) { u16 g0 = k.g; Pl* p = *pp; Nd* r = 0; u16 i = k.i; if (i <= 127) r = &p->e[i]; if (r->g != k.g) TR if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } }
// as ._Z1fPP2Pl2Ky 00b26b44
