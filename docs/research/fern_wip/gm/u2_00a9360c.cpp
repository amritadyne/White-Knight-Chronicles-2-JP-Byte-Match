#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wx { u32 m_0; };
struct W2 { char z[4]; }; static inline bool ok(const Wx* p) { if (!p) return false; return le(p->m_0) == 0x44584753; } static inline const Wx* o1(const Wx* p) { if (!p) return 0; if (le(p->m_0) != 0x44584753) return 0; return p; } static inline const Wx* o2(const void* p) { if (!p) return 0; if (le(((Wx*)p)->m_0) != 0x44584753) return 0; return (Wx*)p; }
const Wx* f(char* p) { return ok((const Wx*)p) ? (const Wx*)p : 0; }
// as ._Z1fPc 00a9360c
