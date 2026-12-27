#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_008f0d20(void*);
extern "C" void fn_008ec750(void*);
extern "C" void fn_008f0cd8(void*);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };

struct M { char a[272]; M() { fn_008f0d20(this); } ~M() { fn_008f0cd8(this); } };
struct N { int a; N() { fn_008ec750(this); } };
struct D_008f05f4 { X x; M m; N n; D_008f05f4(); };
D_008f05f4::D_008f05f4() { }
struct D_008f07b8 { X x; M m; N n; D_008f07b8(); };
D_008f07b8::D_008f07b8() { }
