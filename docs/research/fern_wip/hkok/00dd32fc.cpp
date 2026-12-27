// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32; typedef vector float V4;
struct hkV { V4 q; };
extern const V4 g_01219a90;
struct Cp { hkV v[2]; hkV& n() { return v[1]; } const hkV& n() const { return v[1]; } hkV& p() { return v[0]; } const hkV& p() const { return v[0]; } };
struct Ev { Cp c; void* a; void* b; Ev() {} Ev(void* x, void* y) : a(x), b(y) {} }; struct Cl { virtual ~Cl() {} virtual void c(const Ev& e); float m_4; };
struct FT : Cl { u32 y[2]; hkV off; Cl* m_32; void a(const Ev& e); };
void FT::a(const Ev& e) { Ev t(e.b, e.a); t.c.p().q = vec_madd(off.q, vec_splat(e.c.n().q, 3), e.c.p().q); t.c.n().q = vec_xor(e.c.n().q, g_01219a90); m_32->c(t); m_4 = m_32->m_4; }
// as ._ZN2FT1aERK2Ev 00dd32fc
