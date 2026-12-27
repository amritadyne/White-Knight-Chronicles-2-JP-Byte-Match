extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Mx_00b7f868 { u32 x[6]; inline int lk() { int r = fn_0105af08(this, 0); if (r != 0) fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = "), r)); return r; } inline void ul() { if (fn_0105af28(this) != 0) fn_00c6b7a8(fn_00c61740(co, "[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()")); } };
struct En_00b7f868 { u64 t, d; void* p; };
struct Rg_00b7f868 { int i; En_00b7f868 e[64]; };
struct Gt_00b7f868 { u32 y0[8]; bool b32; u32 p36[8]; float f68; char z0[600]; Rg_00b7f868 r; char z1[24]; Mx_00b7f868 m; char z2[8]; u64 t0; bool on; char z4[36]; int n2320; inline void fl(void* x); inline void sf(float x) { f68 = x; } };
extern "C" int fn_00bcc1d0(const char*, ...);
Gt_00b7f868 g __asm__("lbl_01551208");
static inline u64 tb() { u64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
inline void Gt_00b7f868::fl(void* x) { m.lk(); En_00b7f868* e = r.e + r.i; e->p = x; u64 t = tb(); u64 d = t - t0; e->t = t; e->d = d; t0 = t; r.i = (r.i + 1) % 64; if (on) fn_00bcc1d0("flip %llu, %lld, %d\n", t, d, x); m.ul(); }
extern "C" u64 fn_0105ac08(u32); extern "C" u32 fn_0105ac28(u32, u32);
static inline u32 lb(int n) { return n ? 2 : 0; }
static inline u32 lb2(int n, u32 k) { return (n ? 2 : 0) + k; }
static inline u32 sel(int c, u32 a, u32 b) { return c ? a : b; }
static inline u32 sel2(int c, u32 a, u32 b) { if (c == 0) return a; return b; }
static inline u32 sel3(int c, u32 a, u32 b) { u32 r = b; if (c) r = a; return r; }
static inline u32 sel4(int c, u32 a, u32 b) { u32 r = a; if (!c) r = b; return r; }
static inline u32 sel5(bool c, u32 a, u32 b) { if (c) return a; else return b; }
static inline u32 sel6(bool c, u32 a, u32 b) { if (c) return a; else return b; }
void f_00b7f868(int ev) { if (ev == 0) { u64 a = fn_0105ac08(g.n2320 == 0 ? 0 : 2); u64 b = fn_0105ac08(g.n2320 == 0 ? 1 : 3); g.f68 = (float)(b - a) / 1000.0f / 1000.0f / 1000.0f; g.n2320++; for (int i = 0; i < 8; i++) g.p36[i] = fn_0105ac28(1, i + 4); } else if (ev == 1) { if (!g.b32) g.fl((void*)2000); } }
// as ._Z10f_00b7f868i 00b7f868
