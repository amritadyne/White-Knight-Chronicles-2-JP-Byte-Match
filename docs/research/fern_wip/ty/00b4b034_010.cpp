// flags: -O2
#include "wkc2.h"
struct Rb { s8 rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };
struct Ro : Rb { int d, c; Ro(int c_, int d_) { d = d_; c = c_; } virtual void v0(); };
struct Mi : Ro { Mi(int c_, int d_) : Ro(c_, d_) {} virtual void v0(); };
static inline u32 h(u32 x) { switch (x) { case 0: return 6; case 1: return 1; case 2: return 2; case 3: return 3; case 7: return 7; case 4: return 4; case 5: return 5; case 6: return 6; } return 6; }
struct De : Mi { u32 k; virtual void v0(); De(u32, int, int); };
De::De(u32 k_, int c, int d) : Mi( c, d) { k = h(k_); }
// as ._ZN2DeC1Ejii 00b4b034
