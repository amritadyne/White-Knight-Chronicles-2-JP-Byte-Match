#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static inline int bs(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }
static inline int bu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wi { int m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32; }; struct Wv { char z[8]; s8 m_8, m_9; int m_12, m_16, m_20, z2, m_28, m_32, m_36, m_40, m_44, m_48, z3; }; struct Wh { int a, b; Wv* get(int i) { return (Wv*)(this + 1) + i; } };
static inline Wv* wv(Wh* h) { return (Wv*)(h + 1); } static inline Wv* wx(Wh* h, int i) { Wv* v = (Wv*)(h + 1); return &v[i]; } static inline Wv* wy(void* h, int i) { return (Wv*)((u32)h + 8) + i; }
 struct Rs { char z[36]; Wh* m_36; int m_40, m_44; int m_48; }; extern "C" Rs* fn_00a93b0c(int, const char*);
int f(int id, int i, Wi* o) { Rs* s = fn_00a93b0c(id, "GetWaveInfo"); if (!s || !s->m_36 || i < 0 || s->m_48 - 1 < i) return 0; if (!o) return 1; Wv* w = wv(s->m_36) + i; o->m_0 = w->m_8; o->m_4 = w->m_9; o->m_8 = le(w->m_12); int e = le(w->m_36); if (e >= 0) { o->m_16 = e - le(w->m_28); o->m_12 = le(w->m_40) - le(w->m_28); } else { o->m_16 = -1; o->m_12 = le(w->m_32) - le(w->m_28); } o->m_20 = le(w->m_16); o->m_24 = le(w->m_20); o->m_28 = le(w->m_48); if (o->m_0 != 4 && o->m_0 != 6) o->m_32 = le(w->m_44) * w->m_9; else o->m_32 = le(w->m_44); return 1; }
// as ._Z1fiiP2Wi 00a9466c
