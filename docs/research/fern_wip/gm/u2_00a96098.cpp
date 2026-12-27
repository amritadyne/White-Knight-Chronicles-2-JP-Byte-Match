#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Rs { char z[12]; int m_12; char y[124]; int m_140, m_144; char* m_148; char m_152[256]; int m_408; char w[12]; }; struct Gr { int a; Rs* m_4; int m_8; }; extern Gr g_01538a80_; extern "C" { void fn_00a8047c(void*, void*, int); void fn_00aa5524(float); }
static Rs* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rs* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline void sc1(int k, u32 a) { register u32 r3 __asm__("3") = a; register u32 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
static inline void us(unsigned long long a) { register unsigned long long r3 __asm__("3") = a; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
static inline int bz(Rs* s) { return s->m_408 > 0; } static inline int b2(Rs* s) { return s->m_408 > 0 ? 1 : 0; } static inline u32 b3(Rs* s) { return s->m_408 > 0; } static inline long long b4(Rs* s) { return s->m_408 > 0; }
int f(int id, int w) { Rs* s = stub_00a93b0c(id, "SyncUse"); if (!s) return 0; int r; for (;;) { r = bz(s); if (!w || !r) break; fn_00aa5524(0.0f); us(100); } return r; }
// as ._Z1fii 00a96098
