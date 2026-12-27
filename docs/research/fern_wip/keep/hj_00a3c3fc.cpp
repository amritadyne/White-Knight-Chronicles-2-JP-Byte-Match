#include "wkc2.h"
struct Qq { u32 m_0, m_4, m_8, m_12; void* m_16; int m_20, m_24; };
static u32 __attribute__((noinline)) stub_00a3be08(Qq*, u32*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3c0fc(void*, Qq*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3bde0(Qq*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a3c25c(void*, Qq*, u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline u32 k1(void* p, Qq* q, u32 a) { return stub_00a3c0fc(p, q, a); }
static inline u32 k2(Qq* q) { return stub_00a3bde0(q); }
static inline u32 fl(void* p, Qq* q, u32& a) { u32 r = stub_00a3c0fc(p, q, a); if (r) return r; r = stub_00a3bde0(q); if (r) return r; return stub_00a3c25c(p, q, a); }
static inline u32 f2(void* p, Qq* q, u32& a) { u32 r = k1(p, q, a); if (r == 0) { r = k2(q); if (r == 0) r = stub_00a3c25c(p, q, a); } return r; }
u32 f(Qq* q, int m, void* p) { if (!q) return 2; u32 a = 0; if (m == 0) { if (q->m_24) return 2; } else if (!p) return 2; if (!q->m_0) return 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (!a) { q->m_0 = 0; q->m_4 = 0; return r; } if (m != 1) return r; u32 e = k1(p, q, a); if (e) return e; e = k2(q); if (e) return e; return stub_00a3c25c(p, q, a); }
// as ._Z1fP2QqiPv 00a3c3fc
