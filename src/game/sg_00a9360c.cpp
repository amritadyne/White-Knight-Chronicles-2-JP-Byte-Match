#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wx_00a9360c { u32 m_0; };
struct W2_00a9360c { char z[4]; }; static inline bool ok(const Wx_00a9360c* p) { if (!p) return false; return le(p->m_0) == 0x44584753; } static inline const Wx_00a9360c* o1(const Wx_00a9360c* p) { if (!p) return 0; if (le(p->m_0) != 0x44584753) return 0; return p; } static inline const Wx_00a9360c* o2(const void* p) { if (!p) return 0; if (le(((Wx_00a9360c*)p)->m_0) != 0x44584753) return 0; return (Wx_00a9360c*)p; }
const Wx_00a9360c* f_00a9360c(char* p) { return ok((const Wx_00a9360c*)p) ? (const Wx_00a9360c*)p : 0; }
// as ._Z10f_00a9360cPc 00a9360c
