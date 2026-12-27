extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd_00b01d88 { u32 k, len, x, y; inline Nd_00b01d88() { y = 0; x = 0; len = 0; k = 1; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf_00b01d88 { u32 h; char* base; u32 z;  u32 cur; u32 cap;  u32 last; bool set; inline u32 room() const { return cap - cur; } inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { last = cur; set = true; cur += n; return base + last; } };
extern "C" { Bf_00b01d88* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf_00b01d88*, u32); }
extern void* g __asm__("lbl_G");
struct Pk_00b01d88 { u16 t, n; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; }; struct Dd_00b01d88 { u32 a, b, c, d; }; struct Df_00b01d88 { float a, b, c, d; }; struct Dx_00b01d88 { float a; u32 b; };
struct C_00b01d88 { Bf_00b01d88* b; u32 h; Nd_00b01d88* n; u32 xc; u32 x10; inline u32 cnt(u32 k) const { return k * b->room() / b->z; } inline void grow() { Nd_00b01d88* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd_00b01d88; b->nw(); } };
#define TRAP __asm__ volatile("tw 31,1,1")
extern "C" void* fn_00b32654(Bf_00b01d88*, u32);
static inline u32 mn(u32 a, u32 b) { return a < b ? a : b; }
void* f_00b01d88(C_00b01d88* c, u32 n, u32 a, u32 b) { u32 k = c->x10 / (a * 16 + 296 + (b * 4 >> 8)) / 2; u32 m = c->cnt(k); if (m < n) { c->grow(); m = c->cnt(k); if (n > m) TRAP; } u32 s = c->b->room() * n / m; if (s < n * 2) { TRAP; s = n * 2; } return fn_00b32654(c->b, s); }
// as ._Z10f_00b01d88P10C_00b01d88jjj 00b01d88
