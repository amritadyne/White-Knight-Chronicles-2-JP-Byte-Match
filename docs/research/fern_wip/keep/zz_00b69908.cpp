#include "wkc2.h"
struct Ky { u32 n; void* p; };

static inline bool e8(const u8* x, const u8* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool e64(const u64* x, const u64* y, u32 n) { for (; n; n--, x++, y++) if (*x != *y) return false; return true; }
static inline bool eq(const Ky* a, const Ky* b) { if (a->n != b->n) return false; u32 r = a->n & 7; u32 m = a->n >> 3; const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8; return e8(x, y, r) && e64((const u64*)a->p, (const u64*)b->p, m); }
template <class T> struct Vc { u32 c, n; T* d; T* begin() { return d; } T* end() { return d + n; } };
struct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual Nn* fd(const Ky* s); u32 z; Ky k; Nn* me(const Ky* q) { return eq(&k, q) ? this : 0; } }; inline Nn* Nn::fd(const Ky* q) { return eq(&k, q) ? this : 0; }
struct Tt : Nn { char y[208]; Vc<Nn*> m_224; };
Nn* f(Tt* t, const Ky* k) { Nn* r = t->me(k); if (r) return r; Vc<Nn*>& v = t->m_224; Nn** e = v.begin(); Nn** n = v.end(); for (; e != n; ++e) { r = (*e)->fd(k); if (r) return r; } return r; }
// as ._Z1fP2TtPK2Ky 00b69908
