#include "wkc2.h"
struct Ct { u32 a; int n; }; struct Ob { virtual void v0(); virtual void v1(); Ct* c; }; struct Hb { u32 v; u32* k4; u32 k8; u32 k12; }; struct Wh { u32* k0; u32 k4; Wh() : k0(0), k4(0) {} Wh(Hb* e) : k0(0), k4(0) { if (e) { k0 = e->k4; k4 = e->k8; add(); } } Ob* get() const { if (!k0) return 0; return (Ob*)(*k0 + k4); } void add() { get()->c->n++; } void free() { if (k0) { Ob* o = (Ob*)(*k0 + k4); if (--o->c->n == 0) o->v1(); k0 = 0; k4 = 0; } } ~Wh() { free(); } Wh& operator=(const Wh& o) { if (this != &o) { free(); k0 = o.k0; k4 = o.k4; if (k0) ((Ob*)(*k0 + k4))->c->n++; } return *this; } };
struct TLS { void* f_0; }; extern __thread TLS tls_00bdd1b0_0; extern "C" void fn_00c8f930(void*, void*, int, int);
struct Bs { virtual ~Bs() {} char q[12]; }; struct Ar { Wh* p; int n; int cap; ~Ar() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, p, (int)(cap * sizeof(Wh)), 24); } }; struct Ia : Ar { Wh s[384]; };
struct D_009421c4 : Bs { Wh k16; char r[28]; Ia k52; Wh k3136[12]; ~D_009421c4(); };
D_009421c4::~D_009421c4() {}
