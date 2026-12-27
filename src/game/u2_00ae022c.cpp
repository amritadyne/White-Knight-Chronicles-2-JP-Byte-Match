extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); }
#define likely(x) __builtin_expect(!!(x), 1)
struct RA_00ae022c { u32 proto, shr; u64 key; u32 fl; u32 pd; char nm[8]; };
extern "C" { static __attribute__((noinline)) void stub_fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }
struct T_00ae022c { u32 z0, mg; const char* nm; u32 a, b, c; };
extern "C" { void fn_00ab6c68(void*); void fn_00c5f35c(void*); }
void f_00ae022c(T_00ae022c* t, const char* n) { fn_00ab6c68(t); t->nm = n; t->a = 0; t->b = 0; t->c = 0; fn_00c5f35c(t); t->mg = 0x72776c6b; RA_00ae022c ra; ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; t->a = 0; ra.nm[0] = 0; int r = sc2((u32)&t->a, (u32)&ra, 120); if (__builtin_expect(r != 0, 0)) stub_fn_00adea8c("sys_rwlock_create failed while creating rwlock '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); }
// as ._Z10f_00ae022cP10T_00ae022cPKc 00ae022c
