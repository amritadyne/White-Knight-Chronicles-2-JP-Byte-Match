extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
static inline int sc2(u64 a0, u64 a1, int k) { register u64 p0 __asm__("3") = a0; register u64 p1 __asm__("4") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(p1), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { static __attribute__((noinline)) void stub_fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }
extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); void fn_00ab6c68(void*); int fn_0105af48(void*); int fn_0105b1c8(void*); int fn_0105b228(void*); int fn_0105b268(void*); int fn_0105af28(void*); int fn_0105af08(void*, u64); int fn_0105b1e8(void*, void*, void*); int fn_0105afe8(void*, void*); void fn_00c5f384(void*); void fn_00c5f3ac(void*); void fn_00ac7a50(char*, const char*, u64); }
struct Cd_00adf7ac { u32 a, b; }; struct Mt_00adf7ac { u64 x; u32 y, y2; u64 w; }; struct Iv_00adf7ac { Cd_00adf7ac c; Mt_00adf7ac m; }; extern Iv_00adf7ac iv __asm__("lbl_IV");
extern "C" { int fn_0105af68(u64*, void*, void*, int, u64, u64, const char*); void lbl_TH(u64); }
struct PQ_00adf7ac { int a[7]; int p[5]; u32 st[5]; }; extern PQ_00adf7ac pq __asm__("lbl_PR");
struct PV_00adf7ac { int a[4]; int z[3]; int p[5]; u32 st[5]; };
struct T_00adf7ac { u32 z0, mg; const char* nm; u32 pr; bool on; u32 z[3]; u64 id; };
static inline u32 pk(u32 p) { if (unlikely(p > 4)) return 3; return p; }
void f_00adf7ac(T_00adf7ac* t) { if (likely(!t->on)) { u32 p = t->pr; if (unlikely(p > 4)) p = 3; u32 ss = pq.st[p]; t->id = 0; int r = fn_0105af68(&t->id, (void*)lbl_TH, t, pq.p[p], ss, 1, t->nm); if (unlikely(r != 0)) { stub_fn_00adea8c("sys_ppu_thread_create failed for thread '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); t->id = 0; } else t->on = true; } }
// as ._Z10f_00adf7acP10T_00adf7ac 00adf7ac
