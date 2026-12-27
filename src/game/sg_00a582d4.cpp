#include "wkc2.h"
struct Ad_00a582d4 { int m_0; union { int m_4; u8 b[4]; }; int y[3]; int m_20; int m_24; }; struct Ob_00a582d4 { char z[21]; char m_21[27]; char m_44[32]; int m_76; char w[64]; Ad_00a582d4 m_144; }; struct Qq_00a582d4 { char z[100]; union { int m_100; u8 c[4]; }; }; struct Vt_00a582d4 { int z[11]; int (*m_44)(void*, int, int, int, Ob_00a582d4*, Ob_00a582d4*, int, char*, u64); }; extern "C" { extern const Vt_00a582d4 g_0135441c_; }
extern "C" int  fn_00a43938(char*, int);
extern "C" Qq_00a582d4*  fn_00a59cc8(void*);
extern "C" u64  fn_00a38034(Ad_00a582d4*, int);
static inline int ck(const Ad_00a582d4* a) { if (a->m_0 == 0) return 1; if (a->m_0 == 9) return a->m_4 != 0; return a->m_20 != 0; }
static inline void cp(Ad_00a582d4* d, Qq_00a582d4* q) { if (q->m_100) { d->m_0 = 9; d->m_24 = 0; for (int i = 0; i < 4; i++) d->b[i] = q->c[i]; } else fn_00a38034(d, 0); }
static inline int al(Ob_00a582d4* o) { if (fn_00a43938(o->m_44, 32) == 32) return 0; return ck(&o->m_144); }
static inline bool al2(Ob_00a582d4* o) { return fn_00a43938(o->m_44, 32) != 32 && ck(&o->m_144); }
static inline int al3(Ob_00a582d4* o) { if (fn_00a43938(o->m_44, 32) == 32) return -21; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; } return 0; }
static inline int al4(Ob_00a582d4* o) { if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; } return 0; }
int f_00a582d4(Ob_00a582d4* o, void* k, void* x) { if (fn_00a43938(o->m_44, 32) == 32) goto bad; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) goto bad; } else if (o->m_144.m_20 == 0) goto bad; } if (o->m_76 == 2) { Qq_00a582d4* q = fn_00a59cc8(x); if (!q) return -27; Ad_00a582d4* d = &o->m_144; if (q->m_100) { d->m_0 = 9; d->m_24 = 0; __builtin_memcpy(d->b, q->c, 4); } else fn_00a38034(d, 0); } return g_0135441c_.m_44(x, 1, 243, 196, o, o, 0, o->m_21, (u32)k); bad: return -21; }
// as ._Z10f_00a582d4P11Ob_00a582d4PvS1_ 00a582d4
