// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef unsigned int u32; typedef vector float V4;
struct hkV_00dd32fc { V4 q; };
extern const V4 g_01219aa0;
struct Cp_00dd32fc { hkV_00dd32fc v[2]; hkV_00dd32fc& n() { return v[1]; } const hkV_00dd32fc& n() const { return v[1]; } hkV_00dd32fc& p() { return v[0]; } const hkV_00dd32fc& p() const { return v[0]; } };
struct Ev_00dd32fc { Cp_00dd32fc c; void* a; void* b; Ev_00dd32fc() {} Ev_00dd32fc(void* x, void* y) : a(x), b(y) {} }; struct Cl_00dd32fc { virtual ~Cl_00dd32fc() {} virtual void c(const Ev_00dd32fc& e); float m_4; };
struct FT_00dd32fc : Cl_00dd32fc { u32 y[2]; hkV_00dd32fc off; Cl_00dd32fc* m_32; void a(const Ev_00dd32fc& e); };
void FT_00dd32fc::a(const Ev_00dd32fc& e) { Ev_00dd32fc t(e.b, e.a); t.c.p().q = vec_madd(off.q, vec_splat(e.c.n().q, 3), e.c.p().q); t.c.n().q = vec_xor(e.c.n().q, g_01219aa0); m_32->c(t); m_4 = m_32->m_4; }
// as ._ZN11FT_00dd32fc1aERK11Ev_00dd32fc 00dd32fc
