extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { static __attribute__((noinline)) void stub_fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }
extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); void fn_00ab6c68(void*); int fn_0105af48(void*); int fn_0105b1c8(void*); int fn_0105b228(void*); int fn_0105b268(void*); int fn_0105af28(void*); int fn_0105af08(void*, u64); int fn_0105b1e8(void*, void*, void*); int fn_0105afe8(void*, void*); void fn_00c5f384(void*); void fn_00c5f3ac(void*); void fn_00ac7a50(char*, const char*, u64); }
struct Cd_00adfefc { u32 a, b; bool ok() const; }; struct Mt_00adfefc { u64 x; u32 y, y2; u64 w; bool ok() const; }; struct Iv_00adfefc { Cd_00adfefc c; Mt_00adfefc m; }; extern Iv_00adfefc iv __asm__("lbl_IV");
inline bool Cd_00adfefc::ok() const { return a != 0; } inline bool Mt_00adfefc::ok() const { return iv.m.y != y; }
struct T_00adfefc { u32 z0, mg; const char* nm; u32 z1; Mt_00adfefc m; };
void f_00adfefc(T_00adfefc* t) { if (likely(t->m.ok())) { int r = fn_0105b1c8(&t->m); if (unlikely(r != 0)) stub_fn_00adea8c("sys_lwmutex_destroy failed while destroying mutex '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); } else stub_fn_00adea8c("deleting invalid mutex '%s'\n", t->nm); fn_00ab6d6c(t);  }
// as ._Z10f_00adfefcP10T_00adfefc 00adfefc
