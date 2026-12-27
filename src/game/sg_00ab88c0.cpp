#include "wkc2.h"
typedef long long s64; struct Bk_00ab88c0 { s64 m_0, m_8, m_16, m_24, m_32; s64 m_40, m_48; }; struct Cd_00ab88c0 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(int, const char*); char z[148]; char m_152[72]; int m_224; Bk_00ab88c0* m_228; }; struct Ky_00ab88c0 { const char* m_0; s64 m_8; };
#define LK(x) __builtin_expect(!!(x), 1)
extern "C" { void _Z10f_00acefb0PyPKc(s64*, const char*); s64 _Z10f_00ade780v(); void _Z10f_00adeb80P10T_00adeb80(void*); void _Z10f_00adead4P10T_00adead4(void*); }
struct D16_00ab88c0 { s64 a, b; D16_00ab88c0() : a(0), b(0) {} bool operator==(const D16_00ab88c0& o) const { return a == o.a && b == o.b; } };
void f_00ab88c0(Cd_00ab88c0* c) { _Z10f_00adeb80P10T_00adeb80(c->m_152); for (int i = 0; i < c->m_224; i++) { s64 s = c->m_228[i].m_0; if (s != 2 && s != 3) c->a13(i, "cache-flush"); } _Z10f_00adead4P10T_00adead4(c->m_152); }
// as ._Z10f_00ab88c0P11Cd_00ab88c0 00ab88c0
