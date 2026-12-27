#include "wkc2.h"
struct Nd { Nd* volatile m_0; Nd* m_4; Nd* m_8; u32 m_12; const char* m_16; void* m_20; u8 m_24, m_25; };
extern "C" { u32 fn_00bc8710(const char*) throw(); void* fn_00b2e4dc(u32, u32) throw(); void fn_00bc87a0(char*, const char*) throw(); int fn_00bc97a0(const char*, const char*) throw(); void fn_00b2e380(void*, u32) throw(); }
struct Bf { char* p; u32 n; Bf(const char* s) { if (s) { u32 l = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(l, 8); if (q) { p = q; fn_00bc87a0(q, s); n = l; return; } } p = 0; n = 0; } ~Bf() { if (p && n) fn_00b2e380(p, n); } };
static inline bool lt(const char* a, const char* b) { if (!b) return false; if (!a) return true; return fn_00bc97a0(a, b) < 0; }
struct Mp { u32 m_0; Nd* m_4; Nd* lb(const Bf& k) { Nd* r = m_4; Nd* x = r->m_4; while (!x->m_25) { if (lt(x->m_16, k.p)) x = x->m_8; else { r = x; x = x->m_0; } } return r; }
 Nd* fd(const Bf& k) { Nd* r = lb(k); return r == m_4 || lt(k.p, r->m_16) ? m_4 : r; } };
struct Ow { char z[16]; Mp m; };
void* f(const Ow* o_c, const char* s) { Ow* o = (Ow*)o_c; Nd* r; { Bf k(s); r = o->m.fd(k); } return r != o->m.m_4 ? r->m_20 : 0; }
// as ._Z1fP2OwPKc 00b0ca50
