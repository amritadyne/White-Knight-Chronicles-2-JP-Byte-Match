// flags: -O2
#include "wkc2.h"
struct Ad { u32 a, b; }; struct Tt; struct Sy { u32 m_0; int m_4; int m_8; int y[14]; void* m_68; int m_72; void (*m_76)(void*, u16, u64); int x[5]; u32 m_100; u32 m_104; Ad m_108; u32 m_116; Tt* m_120; };
extern "C" void fn_00a401d8(const u8*, u16*);
extern "C" void fn_00a402dc(const u8*, u32*);
extern "C" void fn_00a40130(const u8*, u8*);
static int __attribute__((noinline)) stub_00a5265c(Tt*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a527d8(Sy*, int, int) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a54084(Sy*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u32 __attribute__((noinline)) stub_00a54608(Sy*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Sy* s, int, const u8* p, int n) { u32 h__ = (u32)s; u16 x = 0; if (!stub_00a5265c(s->m_120)) return 52013; fn_00a401d8(p, &x); if (x != 112) { u32 r = stub_00a527d8(((Sy*)h__), 1, 0); if (r) return r; return 52008; } fn_00a401d8(p + 2, &x); if (x) { u32 r = stub_00a527d8(((Sy*)h__), 1, 0); if (r) return r; return 52008; } if (n != 4) { u32 r = stub_00a527d8(((Sy*)h__), 1, 0); if (r) return r; return 52018; } u32 r = stub_00a54608(((Sy*)h__)); if (r) return r; ((Sy*)h__)->m_8 = 4; return 0; }
// as ._Z1fP2SyiPKhi 00a5470c
