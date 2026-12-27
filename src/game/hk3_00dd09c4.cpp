// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct Shp_00dd09c4 { u32 z[2]; int a8; int m_type; u32 m_16; const Shp_00dd09c4* m_20; u32 z2[6]; V4 m_t[4]; }; struct CB_00dd09c4 { const Shp_00dd09c4* m_s; u32 k; const void* m_m; const CB_00dd09c4* m_p; CB_00dd09c4() {} CB_00dd09c4(const CB_00dd09c4* p) { m_p = p; } void set(const Shp_00dd09c4* s, u32 q) { m_s = s; k = q; } void set2(const Shp_00dd09c4* s, u32 q) { k = q; m_s = s; } };
struct Mt_00dd09c4 { V4 q[4]; void setMul(const void* a, const void* b) __asm__("fn_00c89860"); }; struct CO_00dd09c4;
struct CI_00dd09c4; typedef void (*Fn)(const CB_00dd09c4&, const CB_00dd09c4&, const CI_00dd09c4&, CO_00dd09c4&); struct FE_00dd09c4 { u32 a; Fn f; Fn h; u32 b[2]; }; struct DI_00dd09c4 { char z[416]; u8 m_t[2048]; FE_00dd09c4 m_f[64]; Fn get(int a, int b) const { int t = m_t[b + a * 32]; return m_f[t].h; } }; struct CI_00dd09c4 { const DI_00dd09c4* m_d; };
void f_00dd09c4(const CB_00dd09c4& a, const CB_00dd09c4& b, const CI_00dd09c4& in, CO_00dd09c4& out) { const Shp_00dd09c4* t = a.m_s; Mt_00dd09c4 m; m.setMul(a.m_m, &t->m_t); CB_00dd09c4 c(&a); c.m_m = &m; c.set(t->m_20, 0); Fn g = in.m_d->get(c.m_s->m_type, b.m_s->m_type); g(c, b, in, out); }
// as ._Z10f_00dd09c4RK11CB_00dd09c4S1_RK11CI_00dd09c4R11CO_00dd09c4 00dd09c4
