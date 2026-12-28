#include "wkc2.h"
template <class T_> struct Vw_ : T_ {}; template <class T_> static inline Vw_<T_>* vw_(T_* p) { return (Vw_<T_>*)p; }
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
static inline int bs(int r) { return ((r >> 24) & 0xff) | ((r >> 8) & 0xff00) | ((r << 8) & 0xff0000) | (r << 24); }
static inline int b2(int r) { return (r << 24) | ((r << 8) & 0xff0000) | ((r >> 24) & 0xff) | ((r >> 8) & 0xff00); }

struct Wv { char b[56]; }; struct Bk { char z[36]; Wv* m_36; int m_40, m_44, m_48; char z1[88]; char m_140[4]; }; struct Dm { char z[16]; int m_16; char z2[40]; }; extern "C" { Bk* fn_00a93b0c(int, const char*); extern Dm g_0141b654_; }
Wv* f(int id, int n, char** w) { Bk* b = fn_00a93b0c(id, "FindWave"); if (!b) return 0; if (w) *w = b->m_140; if ((u32)(n + 1000) <= 64) { vw_(&g_0141b654_)->m_16 = le(n + 1000); return (Wv*)&g_0141b654_; } if (!b->m_36 || n < 0 || n >= b->m_48) return 0; return (Wv*)((u32)b->m_36 + 8 + n * 56); }
// as ._Z1fiiPPc 00a95398
