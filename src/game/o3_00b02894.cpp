extern "C" void stub_any();
#include "wkc2.h"
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b02894 { u32 k, len, x, y; inline Nd_00b02894() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b02894 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b02894* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b02894*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b02894 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b02894 { u32 a, b, c, d; }; struct Df_00b02894 { float a, b, c, d; }; struct Dx_00b02894 { float a; u32 b; };
struct C_00b02894 { Bf_00b02894* b; u32 h; Nd_00b02894* n; inline void grow() { Nd_00b02894* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b02894; b->nw(); } };
extern "C" { void* fn_00b32654(Bf_00b02894*, u32); void* fn_00c62684(void*, u32); void fn_00b00ec4(u32, void*); void fn_00b3d670(void*); }
typedef vector float vf;
struct It_00b02894 { u16 a, b; }; struct De_00b02894 { u32 z[3]; u16 n; };
extern "C" { De_00b02894* fn_00b5b350(void*, u32); const It_00b02894* fn_00b5b394(void*, De_00b02894*); void* fn_00b5b3b0(void*, u32); }
void f_00b02894(C_00b02894* c, void* o, u32 x, u32 m) { De_00b02894* e = fn_00b5b350(o, x); const It_00b02894* t = fn_00b5b394(o, e); char* z = (char*)fn_00c62684(c, e->n * 32); u32 k = 0; for (u32 i = 0; i < e->n; i++, t++) { u32 id = t->a; if (!((1 << id) & m)) { k++; void* v = fn_00b5b3b0(o, t->b); Pk_00b02894* y = (Pk_00b02894*)z; z += 32; y->n = 16; ((vf*)y)[1] = *(vf*)v; y->t = 25; y->u.s.c = 0; y->u.i.e = id + 9; y->u.s.d = 0; } } Bf_00b02894* q = c->b; q->set = false; q->cur = q->last + k * 32; }
// as ._Z10f_00b02894P10C_00b02894Pvjj 00b02894
