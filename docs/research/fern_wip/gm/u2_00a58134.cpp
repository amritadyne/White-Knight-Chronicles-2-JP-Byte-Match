#include "wkc2.h"
struct Ad { int m_0; union { int m_4; u8 b[4]; }; int y[3]; int m_20; int m_24; }; struct Ob { char z[21]; char m_21[23]; char m_44[32]; int m_76; char w[64]; Ad m_144; }; struct Qq { char z[100]; union { int m_100; u8 c[4]; }; }; struct Vt { int z[11]; int (*m_44)(void*, int, int, int, Ob*, Ob*, int, char*, u64); }; extern "C" { extern const Vt g_0135441c_; }
static int __attribute__((noinline)) stub_00a43938(char*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static Qq* __attribute__((noinline)) stub_00a59cc8(void*) { Qq* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static u64 __attribute__((noinline)) stub_00a38034(Ad*, int) { u64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline int ck(const Ad* a) { if (a->m_0 == 0) return 1; if (a->m_0 == 9) return a->m_4 != 0; return a->m_20 != 0; }
static inline void cp(Ad* d, Qq* q) { if (q->m_100) { d->m_0 = 9; d->m_24 = 0; for (int i = 0; i < 4; i++) d->b[i] = q->c[i]; } else stub_00a38034(d, 0); }
static inline int al(Ob* o) { if (stub_00a43938(o->m_44, 32) == 32) return 0; return ck(&o->m_144); }
static inline bool al2(Ob* o) { return stub_00a43938(o->m_44, 32) != 32 && ck(&o->m_144); }
static inline int al3(Ob* o) { if (stub_00a43938(o->m_44, 32) == 32) return -21; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; } return 0; }
static inline int al4(Ob* o) { if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; } return 0; }
int f(Ob* o, void* k, void* x) { if (stub_00a43938(o->m_44, 32) == 32) goto bad; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) goto bad; } else if (o->m_144.m_20 == 0) goto bad; } if (o->m_76 == 2) { Qq* q = stub_00a59cc8(x); if (!q) return -27; Ad* d = &o->m_144; if (q->m_100) { d->m_0 = 9; d->m_24 = 0; __builtin_memcpy(d->b, q->c, 4); } else stub_00a38034(d, 0); } return g_0135441c_.m_44(x, 4, 103, 192, o, o, 0, o->m_21, (u32)k); bad: return -21; }
// as ._Z1fP2ObPvS1_ 00a58134
