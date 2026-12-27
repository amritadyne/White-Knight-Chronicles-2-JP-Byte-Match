#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct Kc { u16 z[3]; u16 m_6; u32 m_8; }; struct Kv { u32 m_0; const V4* m_4; }; struct Sv { V4 a[133]; }; struct Sw { char z[80]; V4 v; }; struct Dx { char z[640]; Sv s; };
void f(Dx* d, const Kc* k, const Kv* c) { int n = k->m_6 >> 4; u32 b = k->m_8; const V4* p = c->m_4; if (b + (u32)n > 127) return; if (n) { int i = 0; do { ((Sw*)&d->s.a[b + i])->v = p[i]; i++; } while (i < n); } }
// as ._Z1fP2DxPK2KcPK2Kv 00b41b28
