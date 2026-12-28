#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual void vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[184]; FLT a188; char z189[3]; u32 a192; char z196[62]; u16 a258; u16 a260; char z262[288]; u16 a550; };
 
extern "C" {
int fn_00bc8cc0(WW*, void*, u32, int, void*, void*);

struct FF2 { u16 z; short f2; };
extern "C" void fn_008e3b30(S* s, W* w) { u64 t0; if (w != 0) { void* v = w->v; WW* d = (WW*)w; t0 = (u32)(s->vf15()); if (s->a188 == 0) { fn_00bc8cc0(d, v, (u32)(((((FF2*)t0)->f2) + s->a192)), 0, (void*)((char*)s + 258), (void*)((char*)s + 260)); } else { fn_00bc8cc0(d, v, (u32)(s16(s->a550)), 0, (void*)((char*)s + 258), (void*)((char*)s + 260)); s->a258 = (u16)(u16(s->a258 + -20)); } s->a258 = (u16)(u16(s->a258 + -32)); s->a260 = (u16)(u16(s->a260 + -32)); return; } }
}
