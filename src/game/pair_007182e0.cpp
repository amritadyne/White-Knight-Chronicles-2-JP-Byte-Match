#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[44]; u32 a44; char z48[43263]; FLT a43311; FLT a43312; char z43313[1]; u16 a43314; char z43316[2559]; FLT a45875; };
 
extern "C" {
u32 fn_00048e64(WW*, int, u32);

extern "C" u32 fn_007182e0(S* s, int a1, short a2) { u32 t0; t0 = (u32)(fn_00048e64((WW*)(s->a44 + 1000), 1072, 320)); if (s->a43311 != 0) { if (a2 == 0) { return (u32)(((1093))); } } else { if (s->a43312 != 0) { if (a2 != 0) { if (a2 == 1) { return (u32)(((1093))); } return (u32)(((1087))); } return (u32)(((1086))); } else { if (s->a45875 == 0) { if (a2 == 0) { return (u32)(((t0))); } if (a2 == 1) { if (s->a43314 > 1) { return (u32)(((((char*)t0 + 1)))); } return (u32)(((1086))); } if (a2 != 2) { if (a2 != 3) { if (a2 != 4) { if (a2 != 5) { if (a2 != 6) { return (u32)(((1087))); } if (s->a43314 > 4) { return (u32)(((1093))); } return (u32)(((1087))); } if (s->a43314 > 4) { return (u32)(((1086))); } if (s->a43314 == 4) { return (u32)(((1093))); } return (u32)(((1087))); } if (s->a43314 > 4) { return (u32)(((((char*)t0 + 4)))); } if (s->a43314 == 4) { return (u32)(((1086))); } if (s->a43314 == 3) { return (u32)(((1093))); } return (u32)(((1087))); } if (s->a43314 > 3) { return (u32)(((((char*)t0 + 3)))); } if (s->a43314 == 3) { return (u32)(((1086))); } if (s->a43314 == 2) { return (u32)(((1093))); } return (u32)(((1087))); } if (s->a43314 > 2) { return (u32)(((((char*)t0 + 2)))); } if (s->a43314 == 2) { return (u32)(((1086))); } return (u32)(((1093))); } else { if (a2 != 0) { if (a2 == 1) { return (u32)(((1093))); } return (u32)(((1087))); } } return (u32)(((1086))); } } return (u32)(((1087))); }
}
