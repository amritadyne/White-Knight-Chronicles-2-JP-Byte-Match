// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct Shp { u32 z[2]; int a8; int m_type; u32 m_16; const Shp* m_20; u32 z2[6]; V4 m_t[4]; }; struct CB { const Shp* m_s; u32 k; const void* m_m; const CB* m_p; CB() {} CB(const CB* p) { m_p = p; } void set(const Shp* s, u32 q) { m_s = s; k = q; } void set2(const Shp* s, u32 q) { k = q; m_s = s; } };
struct Mt { V4 q[4]; void setMul(const void* a, const void* b) __asm__("fn_00c89860"); }; struct CO;
struct CI; typedef void (*Fn)(const CB&, const CB&, const CI&, CO&); struct FE { u32 a; Fn f; Fn h; u32 b[2]; }; struct DI { char z[416]; u8 m_t[2048]; FE m_f[64]; Fn get(int a, int b) const { int t = m_t[b + a * 32]; return m_f[t].h; } }; struct CI { const DI* m_d; };
void f(const CB& a, const CB& b, const CI& in, CO& out) { const Shp* t = a.m_s; Mt m; m.setMul(a.m_m, &t->m_t); CB c(&a); c.m_m = &m; c.set(t->m_20, 0); Fn g = in.m_d->get(c.m_s->m_type, b.m_s->m_type); g(c, b, in, out); }
// as ._Z1fRK2CBS1_RK2CIR2CO 00dd09c4
