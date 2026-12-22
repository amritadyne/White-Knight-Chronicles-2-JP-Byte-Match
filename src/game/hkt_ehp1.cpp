#include "wkc2.h"
extern "C" void fn_00b2decc(void* p);
struct Al { ~Al() {} };
struct Pt : Al { void* p; ~Pt() { if (p) { fn_00b2decc(p); p = 0; } } };
struct R { virtual void k(); virtual ~R() {} };
struct C_00c61540 : R { Pt m_4; virtual void k(); virtual ~C_00c61540(); };
C_00c61540::~C_00c61540() {}
struct C_00c61640 : R { Pt m_4; virtual void k(); virtual ~C_00c61640(); };
C_00c61640::~C_00c61640() {}
