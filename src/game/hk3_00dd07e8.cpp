// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct Shp_00dd07e8 { u32 z[2]; int a8; int m_type; u32 m_16; const Shp_00dd07e8* m_20; u32 z2[6]; V4 m_t[4]; }; struct CB_00dd07e8 { const Shp_00dd07e8* m_s; u32 k; const void* m_m; const CB_00dd07e8* m_p; CB_00dd07e8() {} CB_00dd07e8(const CB_00dd07e8* p) { m_p = p; } void set(const Shp_00dd07e8* s, u32 q) { m_s = s; k = q; } void set2(const Shp_00dd07e8* s, u32 q) { k = q; m_s = s; } };
struct Mt_00dd07e8 { V4 q[4]; void setMul(const void* a, const void* b) __asm__("fn_00c89860"); }; struct CO_00dd07e8;
struct CI_00dd07e8; typedef void (*Fn)(const CB_00dd07e8&, const CB_00dd07e8&, const CI_00dd07e8&, CO_00dd07e8&); struct FE_00dd07e8 { u32 a; Fn f; u32 b[3]; }; struct DI_00dd07e8 { char z[416]; u8 m_t[2048]; FE_00dd07e8 m_f[64]; Fn get(int a, int b) const { int t = m_t[b + a * 32]; return m_f[t].f; } }; struct CI_00dd07e8 { const DI_00dd07e8* m_d; };
void f_00dd07e8(const CB_00dd07e8& a, const CB_00dd07e8& b, const CI_00dd07e8& in, CO_00dd07e8& out) { const Shp_00dd07e8* t = a.m_s; Mt_00dd07e8 m; m.setMul(a.m_m, &t->m_t); CB_00dd07e8 c(&a); c.m_m = &m; c.set(t->m_20, 0); Fn g = in.m_d->get(c.m_s->m_type, b.m_s->m_type); g(c, b, in, out); }
// as ._Z10f_00dd07e8RK11CB_00dd07e8S1_RK11CI_00dd07e8R11CO_00dd07e8 00dd07e8
