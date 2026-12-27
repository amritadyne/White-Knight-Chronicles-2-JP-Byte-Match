#include "wkc2.h"
typedef long long s64; struct Bk { s64 m_0, m_8, m_16, m_24, m_32; s64 m_40[2]; }; struct Cd { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(int, const char*); char z[148]; char m_152[72]; int m_224; Bk* m_228; }; struct Ky { const char* m_0; s64 m_8; };
#define LK(x) __builtin_expect(!!(x), 1)
extern "C" { void _Z10f_00acefb0PyPKc(s64*, const char*); s64 _Z10f_00ade780v(); void _Z10f_00adeb80P10T_00adeb80(void*); void _Z10f_00adead4P10T_00adead4(void*); }
struct D16 { s64 a, b; D16() : a(0), b(0) {} bool operator==(const D16& o) const { return a == o.a && b == o.b; } };
static inline bool eq(const s64* a, const s64* b) { return a[0] == b[0] && a[1] == b[1]; }
static inline bool ne(const s64* a, const s64* b) { return a[0] != b[0] || a[1] != b[1]; }
int f(Cd* c, Ky* k) { s64 h[2]; h[0] = h[1] = 0; if (k->m_0) _Z10f_00acefb0PyPKc(h, k->m_0); for (int i = 0; i < c->m_224; i++) { Bk* e = &c->m_228[i];if (e->m_0 == 2) continue; if (k->m_8 != e->m_24) continue; if (LK(k->m_0 != 0)) { if (!eq(e->m_40, h)) continue; } else if (e->m_40[0] != 0) continue; if (e->m_0 == 3) return -2; e->m_0 = _Z10f_00ade780v(); return i; } return -1; }
// as ._Z1fP2CdP2Ky 00ab72c0
