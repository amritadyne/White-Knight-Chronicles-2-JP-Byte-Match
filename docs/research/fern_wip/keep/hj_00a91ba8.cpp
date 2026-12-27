#include "wkc2.h"
typedef long long s64;
static inline s64 sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline s64 sy4(u32 k, u64 a, u64 b, u64 c, u64 d) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r6 __asm__("6") = d; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r6), "+r"(r11) : : "r0", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
union Du { u64 u; struct { u32 a, b; } s; }; struct Jq { char h[48]; Du fl[2122]; int m_17024; void* y; Du cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228, m_20232, m_20236; } __attribute__((aligned(128)));
extern "C" int fn_0105af08(void*, int);
static void __attribute__((noinline)) stub_00a9152c(Jq*) { __asm__ volatile ("" : : : "memory"); }
static inline void put(Jq* q, void* p) { u64 v = ((u64)p & ~255u) | 15; if (q->m_19096 < q->m_19100 && q->cmd[q->m_19096].u == v) { u32 q499 = q->m_19096; q499++; return; } stub_00a9152c(q); q->cmd[q->m_19096].u = v; q->m_19096++; u32 q328 = q->m_20236; q328 = 1; }
void f(Jq* q) { int r = fn_0105af08((char*)q + 512, 0); if (r) { if (1 & g_0141b690_[0]) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3ps3.c", 1114, "failed to job mutex lock (%X)\n", r); } q->m_17024 = 0; q->m_19096 = q->m_20224 = 0; q->m_20228 = 0; q->m_20236 = 0; put(q, (char*)q + 384); }
// as ._Z1fP2Jq 00a91ba8
