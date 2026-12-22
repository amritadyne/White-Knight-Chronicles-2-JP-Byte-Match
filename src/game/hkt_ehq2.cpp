#include "wkc2.h"
struct M { int x; ~M() __asm__("fn_00b89af8"); };
struct R { virtual void k(); virtual ~R() {} };
struct B : R { M m_4; virtual void k(); virtual ~B() {} };
struct C_00c85570 : B { virtual void k(); virtual ~C_00c85570(); };
C_00c85570::~C_00c85570() {}
struct C_00c8578c : B { virtual void k(); virtual ~C_00c8578c(); };
C_00c8578c::~C_00c8578c() {}
struct C_00c857ec : B { virtual void k(); virtual ~C_00c857ec(); };
C_00c857ec::~C_00c857ec() {}
