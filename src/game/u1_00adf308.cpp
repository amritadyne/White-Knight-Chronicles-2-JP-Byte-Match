extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { static __attribute__((noinline)) void stub_fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }
extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); void fn_00ab6c68(void*); int fn_0105af48(void*); int fn_0105b1c8(void*); int fn_0105b228(void*); int fn_0105b268(void*); int fn_0105af28(void*); int fn_0105af08(void*, u64); int fn_0105b1e8(void*, void*, void*); int fn_0105afe8(void*, void*); void fn_00c5f384(void*); void fn_00c5f3ac(void*); char* fn_00ac7a50(char*, const char*, u64); }
struct Cd_00adf308 { u32 a, b; }; struct Mt_00adf308 { u64 x, y, w; }; struct Iv_00adf308 { Cd_00adf308 c; Mt_00adf308 m; }; extern Iv_00adf308 iv __asm__("lbl_IV");
static inline void iset(Mt_00adf308* p) { Mt_00adf308 x = iv.m; *p = x; }
static inline void ic2(Mt_00adf308* p) { *p = iv.m; }
struct A_00adf308 { u32 p, r; char n[8]; };
static inline char* ns(char* d, const char* s) { return (char*)fn_00ac7a50(d, s, 8); }
struct T_00adf308 { u32 z0, mg; const char* nm; u32 z1; Mt_00adf308 m; };
void f_00adf308(T_00adf308* t, const char* n) { fn_00ab6c68(t); t->nm = n; fn_00c5f3ac(t); t->mg = 0x6d757478; A_00adf308 at; at.p = 2; at.n[0] = 0; at.r = 16; ns(at.n, n); t->m.x = iv.m.x; t->m.y = iv.m.y; t->m.w = iv.m.w; int r = fn_0105afe8(&t->m, &at); if (unlikely(r != 0)) stub_fn_00adea8c("sys_lwmutex_create failed while creating mutex '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); }
// as ._Z10f_00adf308P10T_00adf308PKc 00adf308
