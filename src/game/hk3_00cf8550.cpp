#include "wkc2.h"
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); struct Mb { const char* n; const Cl* c; const Cl& gc() const __asm__("fn_00c94ab0"); }; const Mb& mb(int i) const __asm__("fn_00c92b9c"); };
struct Em {}; struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm() __asm__("fn_00cb8e40"); };
struct Ob { char c; Ob() __asm__("fn_00d1d308"); void g(const Cl*, Pm&) __asm__("fn_00d1e4c0"); }; extern "C" void fn_01056b24(const Cl* const*);
void f(const Cl* const* l) { fn_01056b24(l); Ob o; Pm m; for (int i = 0; l[i]; i++) o.g(l[i], m); }
// as ._Z1fPKPK2Cl 00cf8550
