#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct S4;  struct S4 { u64 a0; /* overlap 3 u8 */ }; struct S { char z0[4]; S4* a4; };
 
extern "C" {


extern "C" int fn_0041d890(S* s, int a1) { if (s->a4 != 0) { switch (a1 + -5) { case 0: return ((s->a4->a0 >> 35) & 0x1); break; case 18: return ((s->a4->a0 >> 22) & 0x1); break; case 17: return ((s->a4->a0 >> 23) & 0x1); break; case 16: return ((s->a4->a0 >> 24) & 0x1); break; case 15: return ((s->a4->a0 >> 25) & 0x1); break; case 14: return ((s->a4->a0 >> 26) & 0x1); break; case 13: return ((s->a4->a0 >> 27) & 0x1); break; case 12: return ((s->a4->a0 >> 28) & 0x1); break; case 11: return ((s->a4->a0 >> 29) & 0x1); break; case 10: return ((s->a4->a0 >> 30) & 0x1); break; case 9: return ((s->a4->a0 >> 31) & 0x1); break; case 8: return (FIELD(u8, s->a4, 3) & 0x1); break; case 7: return ((s->a4->a0 >> 33) & 0x1); break; case 6: return ((s->a4->a0 >> 34) & 0x1); break; case 5: return ((s->a4->a0 >> 20) & 0x1); break; case 4: return ((s->a4->a0 >> 19) & 0x1); break; default: return 0; break; } } return 0; }
}
