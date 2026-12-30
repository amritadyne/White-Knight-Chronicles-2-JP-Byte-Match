#include "wkc2.h"
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); struct Mb { const char* n; const Cl* c; const Cl& gc() const __asm__("fn_00c94ab0"); }; const Mb& mb(int i) const __asm__("fn_00c92b9c"); };
struct Sm { u32 a[4]; Sm() __asm__("fn_01056a94"); void in(const char* k, const void* v) __asm__("fn_01056a84"); };
struct Rg { u32 z[3]; Sm m_12; void rg(const Cl* c, const char* n); };
void Rg::rg(const Cl* c, const char* n) { m_12.in(n ? n : c->nm(), c); }
// as ._ZN2Rg2rgEPK2ClPKc 00cee780
