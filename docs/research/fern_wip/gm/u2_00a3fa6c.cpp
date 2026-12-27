#include "wkc2.h"
struct Pp { int a, b; }; struct Ad { char z[22]; u16 m_22; u32 m_24; void* m_28; }; struct Bp { u32 a, b; }; struct Bf { Bp m_0[8]; u32 m_64; int m_68; }; struct Sm { u32 z[7]; }; struct Dt { char z[164]; u32 m_164; u32 m_168; char* m_172; };
extern "C" void* fn_00a402a4(u8*, u32);
static u32 __attribute__((noinline)) stub_00a46bb8(Dt*, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a41a38(Sm*, void*, Dt*, int) { __asm__ volatile ("" : : : "memory"); }
static void* __attribute__((noinline)) stub_00a3f6c4(Sm*, Dt*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" void* fn_00a419b0(Sm*, u32*);
extern "C" void* fn_00a2d648(void*, u32*, Pp*, u16*, u16*);
extern "C" void* fn_00a332d8(u64, u32, u32, u32, Bf*);
static inline void ad(Bf* b, u32 p, u32 n) { b->m_0[b->m_68].a = p; b->m_0[b->m_68].b = n; b->m_64 += n; b->m_68++; }
u32 f(Ad* o) { Dt d; u8 bf[176]; Bf b; Sm s; Pp id; u32 fam; u8 hd[4]; u32 n; u16 p; u16 q; if (!o) return 1; fn_00a402a4(hd, o->m_24 + 180); u32 r = stub_00a46bb8(&d, 0); if (r) return r; d.m_168 = 0; d.m_164 = o->m_24; d.m_172 = 0; stub_00a41a38(&s, bf, &d, 1); stub_00a3f6c4(&s, &d); fn_00a419b0(&s, &n); b.m_64 = 0; b.m_68 = 0; ad(&b, (u32)o->m_28, o->m_24); ad(&b, (u32)bf, n); ad(&b, (u32)hd, 4); fn_00a2d648(o, &fam, &id, &p, &q); return (u32)fn_00a332d8(*(u64*)&id, o->m_22, 0, 33, &b); }
// as ._Z1fP2Ad 00a3fa6c
