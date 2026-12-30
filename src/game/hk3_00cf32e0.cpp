#include "wkc2.h"
struct Em {}; struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } hkBool(const hkBool& o) : v(o.v) {} };
struct Cl { struct Mb { const char* n; const Cl* c; const Cl& gc() const __asm__("fn_00c94ab0"); }; const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); };
struct Sm { u32 a[4]; Sm(Em t = Em()) __asm__("fn_01056a94"); ~Sm() __asm__("fn_01056ae4"); u32 gk(const char* k) const __asm__("fn_01056af4"); hkBool iv(u32 i) const __asm__("fn_01056ad4"); const char* gv(u32 i) const __asm__("fn_01056b34"); const char* kk(u32 i) const __asm__("fn_01056ab4"); u32 it() const __asm__("fn_01056aa4"); void in(const char* k, const void* v) __asm__("fn_01056a84"); };
enum HR { OK, FL };
typedef HR (*Fn)(void*, const Cl&, void*);
HR xg(void* r, const Cl& c, Sm& m, Fn f, void* p) __asm__("fn_00cf32e0");
HR xg(void* r, const Cl& c, Sm& m, Fn f, void* p) { if (m.iv(m.gk(c.nm()))) return OK; if (f(r, c, p) == FL) return FL; m.in(c.nm(), (const void*)1); if (c.pa()) { if (xg(r, *c.pa(), m, f, p) == FL) return FL; } for (int i = 0; i < c.nn(); i++) { const Cl::Mb& b = c.mb(i); if (b.c) { if (xg(r, b.gc(), m, f, p) == FL) return FL; } } return OK; }
// as .fn_00cf32e0 00cf32e0
