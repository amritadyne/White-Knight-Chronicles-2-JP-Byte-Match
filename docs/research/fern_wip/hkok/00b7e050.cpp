extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Wb { u32 first, z, size; }; struct Cb { Wb* p; u32 cur; inline u32 us(Wb* q) { return cur - q->first; } inline u32 al(u32 n, u32 a) { u32 o = (cur + a - 1) & -a; Wb* q = p; u32 b = q->first; cur = o + n; if (cur - b > q->size) { fn_00c6b7a8(fn_00c61740(co, "MSG")); return 0; } return o; } };
struct T { char z[448]; Cb* pa[2]; u32 ia; Cb* pb[2]; u32 ib; };
int f(T* t, u32 n, u32 a, u32* out) { Cb* c = t->pa[t->ia]; u32 o = c->al(n, a); if (!o) return -1; *out = o; return 0; }
// as ._Z1fP1TjjPj 00b7e050
