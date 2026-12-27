#include "wkc2.h"
struct Pp_00a3f8d0 { int a, b; }; struct Ad_00a3f8d0 { char z[22]; u16 m_22; u32 m_24; u32 m_28; }; struct Bp_00a3f8d0 { u32 a, b; }; struct Bf_00a3f8d0 { Bp_00a3f8d0 m_0[8]; u32 m_64; int m_68; }; struct Sm_00a3f8d0 { u32 z[7]; }; struct Dt_00a3f8d0 { char z[164]; u32 m_164; u32 m_168; u32 m_172; };
extern "C" void* fn_00a402a4(u8*, u32);
extern "C" u32  fn_00a46bb8(Dt_00a3f8d0*, int);
extern "C" void  fn_00a41a38(Sm_00a3f8d0*, void*, Dt_00a3f8d0*, int);
extern "C" { static void* __attribute__((noinline)) stub_00a3f560(Sm_00a3f8d0*, Dt_00a3f8d0*) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" void* fn_00a419b0(Sm_00a3f8d0*, u32*);
extern "C" void* fn_00a2d648(void*, u32*, Pp_00a3f8d0*, u16*, u16*);
extern "C" void* fn_00a332d8(u64, u32, u32, u32, Bf_00a3f8d0*);
static inline void ad(Bf_00a3f8d0* b, u32 p, u32 n) { b->m_0[b->m_68].a = p; b->m_0[b->m_68].b = n; b->m_64 += n; b->m_68++; }
u32 f_00a3f8d0(Ad_00a3f8d0* o) { Dt_00a3f8d0 d; u8 bf[176]; Bf_00a3f8d0 b; Sm_00a3f8d0 s; Pp_00a3f8d0 id; u32 fam; u8 hd[4]; u32 n; u16 p; u16 q; if (!o) return 1; fn_00a402a4(hd, o->m_24 + 180); u32 r = fn_00a46bb8(&d, 0); if (r) return r; d.m_168 = 0; d.m_164 = o->m_24; d.m_172 = 0; fn_00a41a38(&s, bf, &d, 1); stub_00a3f560(&s, &d); fn_00a419b0(&s, &n); b.m_64 = 0; b.m_68 = 0; ad(&b, o->m_28, o->m_24); ad(&b, (u32)bf, n); ad(&b, (u32)hd, 4); fn_00a2d648(o, &fam, &id, &p, &q); return (u32)fn_00a332d8(*(u64*)&id, o->m_22, 0, 34, &b); }
// as ._Z10f_00a3f8d0P11Ad_00a3f8d0 00a3f8d0
