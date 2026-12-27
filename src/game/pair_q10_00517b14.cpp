#include "wkc2.h"
struct T { int a[14]; void* f56; }; struct S { int a, b, c; };
extern "C" void stub_any();
extern "C" void fn_00035ad4(u32);
extern "C" T* fn_0051387c(void*);
extern "C" void fn_001ffa04(void*, void*);
extern "C" S K(s64);
extern "C" void fn_00c05a54(void*, S, void*);
struct Bz { char p[60]; virtual ~Bz() __asm__("fn_005195c8"); virtual void k(); };
struct D_00517b14 : Bz { void* f64; void* f68; u32 f72; char q[16]; int f92; virtual ~D_00517b14(); virtual void k(); };
D_00517b14::~D_00517b14() { if (f72 != -1) { fn_00035ad4(f72); f72 = -1; }
 if (f64) { if (f68) { T* x = fn_0051387c(f68); if (x && x->f56) fn_001ffa04(x->f56, f64); }
  if (f64) { fn_00c05a54(f64, K(f92), f64); f64 = 0; } }
 f64 = 0; }
