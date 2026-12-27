#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Rq_00aae458 { int z; s64* m_4; s64* m_8; int y[2]; char* m_20; s64 m_24; int m_32; }; extern "C" { static void __attribute__((noinline)) stub_00aacdf8(const char*, Rq_00aae458*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { int fn_01058a48(int, s64, int, u64*); int fn_01058aa8(int, void*, u64, u64*); static void __attribute__((noinline)) stub_00aad7d4(const char*, ...) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00aac7c8() { __asm__ volatile ("" : : : "memory"); } }
static inline int io(int k, s64 at, char* p, int n) { u64 a, b; stub_00aac7c8(); int r = fn_01058a48(k, at, 0, &a); if (r) return -__builtin_abs(r); r = fn_01058aa8(k, p, n, &b); if (r) return -__builtin_abs(r); return b; }
s64 f_00aae458(int m, int j, Rq_00aae458* q) { if (g_0141c3d0_[0] & 8) stub_00aacdf8("Host write", q); char* p = q->m_20; for (int i = 0; i < q->m_32; ) { int c = io(*q->m_4, i + q->m_24, p + i, q->m_32 - i); if (c < 0) { if (g_0141c3d0_[0] & 8) stub_00aad7d4("Host write err (%X)\n", c); return -1; } i += c; } return q->m_32; }
// as ._Z10f_00aae458iiP11Rq_00aae458 00aae458
