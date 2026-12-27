#include "wkc2.h"
struct V0 { V0() __asm__("fn_00bc4780"); virtual ~V0(); virtual void k(); int a; }; struct V1 : V0 { V1() {} virtual ~V1(); virtual void k(); }; struct V2 : V1 { V2() {} virtual ~V2(); virtual void k(); };struct D_002aa82c : V2 { D_002aa82c(); virtual ~D_002aa82c(); virtual void k(); }; D_002aa82c::D_002aa82c() {}
