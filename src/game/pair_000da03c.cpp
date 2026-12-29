#include "wkc2.h"
#include "wkc2_ppu.h"
extern "C" { void fn_00bc37a0(void*); void fn_00bc3740(void*); }
struct Rc { void* p; Rc() : p(0) {} Rc(void* o) : p(o) { if (p) fn_00bc37a0(p); } Rc(const Rc& o) : p(o.p) { if (p) fn_00bc37a0(p); } ~Rc() { clr(); } void clr() { if (p) { fn_00bc3740(p); p = 0; } } Rc& operator=(const Rc& o) { if (this != &o) { clr(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
extern "C" { void fn_000c3668(void*); void fn_000d6678(void*); void fn_000d223c(void*, float, float, float, float); void fn_000d225c(void*, float, float, float, float); void fn_000d5154(void*, vector float); void fn_000d91a4(void*, const Rc&, const Rc&); }
struct S { u32 k0, k4; u32 k8[8]; u32 k40; };
extern "C" void fn_000da03c(S* s, const Rc& a, const Rc& b) { fn_000c3668(s); void* q9 = &s->k40; fn_000d6678(q9); fn_000d223c(q9, 0.0f, 0.0f, 1.0f, 1.0f); fn_000d225c(q9, 0.0f, 0.0f, 1.0f, 1.0f); fn_000d5154(q9, vsplat(1.0f)); fn_000d91a4(&s->k8, Rc(a), Rc(b)); }
