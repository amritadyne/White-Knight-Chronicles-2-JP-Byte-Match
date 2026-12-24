extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Mx_00b7eec4 { u32 x[6]; inline int lk() { int r = fn_0105af08(this, 0); if (r != 0) fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = "), r)); return r; } inline void ul() { if (fn_0105af28(this) != 0) fn_00c6b7a8(fn_00c61740(co, "[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()")); } };
struct En_00b7eec4 { u64 t, d; void* p; };
struct Rg_00b7eec4 { int i; En_00b7eec4 e[64]; };
struct Gt_00b7eec4 { char z0[672]; Rg_00b7eec4 r; char z1[24]; Mx_00b7eec4 m; char z2[8]; u64 t0; bool on; inline void fl(void* x); };
extern "C" int fn_00bcc1d0(const char*, ...);
Gt_00b7eec4 g __asm__("lbl_01551208");
static inline u64 tb() { u64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
inline void Gt_00b7eec4::fl(void* x) { m.lk(); En_00b7eec4* e = r.e + r.i; e->p = x; u64 t = tb(); u64 d = t - t0; e->t = t; e->d = d; t0 = t; r.i = (r.i + 1) % 64; if (on) fn_00bcc1d0("flip %llu, %lld, %d\n", t, d, x); m.ul(); }
void f_00b7eec4(void* x) { g.fl(x); }
// as ._Z10f_00b7eec4Pv 00b7eec4
