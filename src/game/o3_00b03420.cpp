extern "C" void stub_any();
#include "wkc2.h"
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b03420 { u32 k, len, x, y; inline Nd_00b03420() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b03420 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b03420* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b03420*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b03420 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b03420 { u32 a, b, c, d; }; struct Df_00b03420 { float a, b, c, d; }; struct Dx_00b03420 { float a; u32 b; };
struct C_00b03420 { Bf_00b03420* b; u32 h; Nd_00b03420* n; inline void grow() { Nd_00b03420* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b03420; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b03420*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
typedef vector float vf;
static inline void* cp(Bf_00b03420* b, const u32* s) { u32* a = (u32*)fn_00b32654(b, 16); a[0] = s[0]; a[1] = s[1]; a[2] = s[2]; a[3] = s[3]; return a; }
void f_00b03420(C_00b03420* c, u32 i, const u32* v) { void* d = cp(c->b, v); Pk_00b03420* p = (Pk_00b03420*)fn_00c62684(c, 32); p->n = 16; ((vf*)p)[1] = *(vf*)d; p->u.s.c = 0; p->t = 25; p->u.s.d = 0; p->u.i.e = i + 9; Bf_00b03420* q = c->b; q->set = false; q->cur = q->last + 32; }
// as ._Z10f_00b03420P10C_00b03420jPKj 00b03420
