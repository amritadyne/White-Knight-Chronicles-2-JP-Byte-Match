#include "wkc2.h"
extern "C" void fn_00b2decc(void* p);
struct Al { ~Al() {} };
struct Pt : Al { void* p; ~Pt() { if (p) { fn_00b2decc(p); p = 0; } } };
struct R { virtual void k(); virtual ~R() {} };
struct C_00c615cc : R { Pt m_4; virtual void k(); virtual ~C_00c615cc(); };
C_00c615cc::~C_00c615cc() {}
struct C_00c616cc : R { Pt m_4; virtual void k(); virtual ~C_00c616cc(); };
C_00c616cc::~C_00c616cc() {}
