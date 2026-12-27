extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
struct Mx_00b7f518 { u32 x[6]; inline int lk() { int r = fn_0105af08(this, 0); if (r != 0) fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = "), r)); return r; } inline void ul() { if (fn_0105af28(this) != 0) fn_00c6b7a8(fn_00c61740(co, "[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()")); } };
struct En_00b7f518 { u64 t, d; void* p; };
struct Rg_00b7f518 { int i; En_00b7f518 e[64]; };
struct Gt_00b7f518 { char y0[76]; float f76; char y1[588]; int n668; Rg_00b7f518 r; char z1[24]; Mx_00b7f518 m; char z2[8]; u64 t0; bool on; char z4[3]; u32 n2284; u32 n2288; int n2292, n2296, n2300; bool b2304; u64 n2312; inline void fl(void* x); };
extern "C" int fn_00bcc1d0(const char*, ...);
Gt_00b7f518 g __asm__("lbl_01551208");
static inline u64 tb() { u64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
inline void Gt_00b7f518::fl(void* x) { m.lk(); En_00b7f518* e = r.e + r.i; e->p = x; u64 t = tb(); u64 d = t - t0; e->t = t; e->d = d; t0 = t; r.i = (r.i + 1) % 64; if (on) fn_00bcc1d0("flip %llu, %lld, %d\n", t, d, x); m.ul(); }
static inline u64 sc0(int k) { register u64 p1 __asm__("3"); register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "=r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" u32* fn_0105ad88(u8);
void f_00b7f518() { if (g.n2292) { g.n2292 = 0; return; } int a = g.n2296; int b = g.n2300; while (a != b) { *fn_0105ad88(b + 66) = 0; b = (b + 1) & 1; } g.n2300 = a; g.b2304 = 0; g.n668++; g.fl((void*)2); u64 h = sc0(147); u64 t = tb(); float r = (double)(t - g.n2312) / (double)h; g.n2312 = t; g.f76 = r; g.m.lk(); g.n2284 = 0; g.m.ul(); }
// as ._Z10f_00b7f518v 00b7f518
