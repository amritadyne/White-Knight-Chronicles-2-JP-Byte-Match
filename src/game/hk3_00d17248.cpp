#include "wkc2.h"
struct Em {}; struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } hkBool(const hkBool& o) : v(o.v) {} };
struct Cl { struct Mb { const char* n; const Cl* c; const Cl& gc() const __asm__("fn_00c94ab0"); }; const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); };
struct Sm { u32 a[4]; Sm(Em t = Em()) __asm__("fn_01056a94"); ~Sm() __asm__("fn_01056ae4"); u32 gk(const char* k) const __asm__("fn_01056af4"); hkBool iv(u32 i) const __asm__("fn_01056ad4"); const char* gv(u32 i) const __asm__("fn_01056b34"); const char* kk(u32 i) const __asm__("fn_01056ab4"); u32 it() const __asm__("fn_01056aa4"); void in(const char* k, const void* v) __asm__("fn_01056a84"); };
enum HR { OK, FL };
struct Rg { u32 z[11]; Sm m_44, m_60; void mg(const Sm& s); };
void Rg::mg(const Sm& s) { for (u32 i = s.it(); s.iv(i); ) { const char* v = s.gv(i); const char* k = s.kk(i); m_44.in(v, k); m_60.in(k, v); } }
// as ._ZN2Rg2mgERK2Sm 00d17248
