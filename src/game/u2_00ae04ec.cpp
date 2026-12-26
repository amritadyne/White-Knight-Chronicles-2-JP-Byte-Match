extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); }
#define likely(x) __builtin_expect(!!(x), 1)
extern "C" { static __attribute__((noinline)) void stub_fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }
struct T_00ae04ec { u32 z[2]; const char* nm; u32 id; };
void f_00ae04ec(T_00ae04ec* t) { if (likely(t->id != 0)) { int r = sc1(t->id, 121); if (__builtin_expect(r != 0, 0)) stub_fn_00adea8c("sys_rwlock_destroy failed while destroying rwlock '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); } else stub_fn_00adea8c("deleting invalid rwlock '%s'\n", t->nm); fn_00ab6d6c(t); }
// as ._Z10f_00ae04ecP10T_00ae04ec 00ae04ec
