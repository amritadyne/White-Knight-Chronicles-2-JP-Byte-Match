extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00c62684 { u32 k, len, x, y; inline Nd_00c62684() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00c62684 { u32 h; char* base; int z;  u32 cur; u32 cap;  u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00c62684* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00c62684*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00c62684 { u16 t, n; u32 a; u32 b, c; u32 d; };
struct C_00c62684 { Bf_00c62684* b; u32 h; Nd_00c62684* n; inline void grow() { Nd_00c62684* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00c62684; b->nw(); } };
char* f_00c62684(C_00c62684* c, u32 n) { if (!c->b->fit(n)) c->grow(); return (char*)c->b->get(n); }
// as ._Z10f_00c62684P10C_00c62684j 00c62684
