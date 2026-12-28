#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_0065d664_a0_13c; struct S { char z0[316]; unk_0065d664_a0_13c* a316; };
struct unk_0065d664_a0_13c { char pad_0[112]; u64 f_70; }; 
extern "C" {
int fn_0004ee0c(WW*, void*, int, int, void*, int); s64 fn_0007bae4(u64); void fn_00bc2f30(void*, int, int); int fn_0007bb7c(void*, int, s64, int, int); int fn_0004eb80(WW*, void*, int, int, int, int); void fn_0004dfc8(WW*, void*, u32, int, bool);

extern "C" void fn_0065d664(S* s, W* w) { s64 t1; int v1; if (s->a316 != 0) { void* v = w->v; WW* d = (WW*)w; fn_0004ee0c(d, v, 602, 0, (void*)(s->a316), 0); t1 = (fn_0007bae4((u64)(s->a316->f_70))); fn_00bc2f30((void*)((char*)s + 478), 0, 128); fn_00bc2f30((void*)((char*)s + 606), 0, 128); fn_0007bb7c((void*)((char*)s + 606), 128, t1, 8, -1); fn_0004ee0c(d, v, 603, 0, (void*)((char*)s + 606), 268435968); fn_0004eb80(d, v, 603, 0, 22, 22); fn_0007bb7c((void*)((char*)s + 478), 128, t1, -1, 7); fn_0004ee0c(d, v, 604, 0, (void*)((char*)s + 478), 268435968); fn_0004eb80(d, v, 604, 0, 22, 22); fn_0004dfc8(d, v, 602, 1, 1); fn_0004dfc8(d, v, 603, 1, 1); fn_0004dfc8(d, v, 604, 1, 1); } else {  } return; }
}
