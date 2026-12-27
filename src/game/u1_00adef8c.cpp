extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { static __attribute__((noinline)) void stub_fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }
extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); void fn_00ab6c68(void*); int fn_0105af48(void*); int fn_0105b1c8(void*); int fn_0105b228(void*); int fn_0105b268(void*); int fn_0105af28(void*); int fn_0105af08(void*, u64); int fn_0105b1e8(void*, void*, void*); int fn_0105afe8(void*, void*); void fn_00c5f384(void*); void fn_00c5f3ac(void*); void fn_00ac7a50(char*, const char*, u64); }
struct Cd_00adef8c { u32 a, b; }; struct Mt_00adef8c { u64 x; u32 y, y2; u64 w; }; struct Iv_00adef8c { Cd_00adef8c c; Mt_00adef8c m; }; extern Iv_00adef8c iv __asm__("lbl_IV");
extern "C" void fn_00c5f35c(void*);
struct RA_00adef8c { u32 proto, shr; u64 key; int fl; int pd; char nm[8]; };
struct T_00adef8c { u32 z0, mg; const char* nm; u32 a, b, c; };
void f_00adef8c(T_00adef8c* t, const char* n) { fn_00ab6c68(t); t->nm = n; t->a = 0; t->b = 0; t->c = 0; fn_00c5f35c(t); t->mg = 0x72776c6b; RA_00adef8c ra; ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; t->a = 0; ra.nm[0] = 0; int r = sc2((u32)&t->a, (u32)&ra, 120); if (__builtin_expect(r != 0, 0)) stub_fn_00adea8c("sys_rwlock_create failed while creating rwlock '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); }
// as ._Z10f_00adef8cP10T_00adef8cPKc 00adef8c
