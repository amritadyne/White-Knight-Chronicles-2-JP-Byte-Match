#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8ba0(void*);
extern "C" void fn_00bc8b90(void*);
extern "C" void fn_00bc90e0(void*, int);
struct Bs { char p[264]; Bs() __asm__("fn_00bc8bc0"); virtual ~Bs() __asm__("fn_00bc8bb0"); virtual void k(); void fin() { fn_00bc8ba0(this); } };
struct X : Bs { X* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };

struct E { char p[28]; ~E() { fn_00bc90e0(this, 1); } };
struct M { char p[4008]; ~M() { fn_00bc8b90(this); } };
struct D_00902dfc { X x; char q[72]; M m; M m2; char r[44]; E e[5]; ~D_00902dfc(); };
D_00902dfc::~D_00902dfc() { }
struct D_00903300 { X x; char q[72]; M m; M m2; char r[44]; E e[5]; ~D_00903300(); };
D_00903300::~D_00903300() { }
