#include "wkc2.h"
struct M { int x; ~M() __asm__("fn_00b89af8"); };
struct R { virtual void k(); virtual ~R() {} };
struct B : R { M m_4; virtual void k(); virtual ~B() {} };
struct C_00c85480 : B { virtual void k(); virtual ~C_00c85480(); };
C_00c85480::~C_00c85480() {}
struct C_00c854f8 : B { virtual void k(); virtual ~C_00c854f8(); };
C_00c854f8::~C_00c854f8() {}
struct C_00c85714 : B { virtual void k(); virtual ~C_00c85714(); };
C_00c85714::~C_00c85714() {}
