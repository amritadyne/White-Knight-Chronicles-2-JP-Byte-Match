extern "C" void stub_any();
#include "wkc2.h"
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b066c4 { u32 k, len, x, y; inline Nd_00b066c4() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b066c4 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b066c4* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b066c4*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b066c4 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b066c4 { u32 a, b, c, d; }; struct Df_00b066c4 { float a, b, c, d; }; struct Dx_00b066c4 { float a; u32 b; };
struct C_00b066c4 { Bf_00b066c4* b; u32 h; Nd_00b066c4* n; inline void grow() { Nd_00b066c4* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b066c4; b->nw(); } inline void* al(u32 k) { if (!b->fit(k)) grow(); return b->get(k); } inline void* al2(u32 k) { if (b->fit(k)) return b->get(k); grow(); return b->get(k); } };
extern "C" { void* fn_00b32654(Bf_00b066c4*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
typedef vector float vf;
struct M3_00b066c4 { vf a, b, c; };
static inline void vc(void* r, const void* m) { vf* d = (vf*)r; const vf* s = (const vf*)m; for (int i = 0; i < 3; i++) *d++ = *s++; }
void f_00b066c4(C_00b066c4* c, const M3_00b066c4* m) { if (!c->b->fit(16)) c->grow(); Bf_00b066c4* b = c->b; u32 o = b->cur; b->last = o; char* z = b->base; b->set = true; b->cur = o + 16; M3_00b066c4* r = (M3_00b066c4*)fn_00b32654(c->b, 48); vc(r, m); Pk_00b066c4* p = (Pk_00b066c4*)(z + o); p->n = 0; p->t = 22; p->u.s.e = 0; p->u.s.c = 0; p->u.s.g = (u32)r; p->u.s.d = 48; Bf_00b066c4* q = c->b; q->set = false; q->cur = q->last + 16; }
// as ._Z10f_00b066c4P10C_00b066c4PK11M3_00b066c4 00b066c4
