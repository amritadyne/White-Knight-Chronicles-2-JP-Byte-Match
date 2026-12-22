#include "wkc2.h"
extern "C" void fn_00b2decc(void* p); extern "C" void fn_00b2e380(void* p, u32 n); extern "C" void fn_00b2dfdc(void* p, u32 n);
struct Al { ~Al() {} };
struct Pt { void* p; ~Pt() { if (p) { fn_00b2decc(p); p = 0; } } };
struct Arr : Al { u32 cap; u32 n; Pt* d; void clear() { if (d) { for (u32 i = 0; i < n; i++) d[i].~Pt(); fn_00b2e380(d, cap * 4); d = 0; cap = 0; n = 0; } } ~Arr() { clear(); } };
struct R { virtual ~R() __asm__("fn_00b2e0b0"); int m_4; };
struct C_00c61150 : R { Arr m_8; virtual void k(); virtual ~C_00c61150(); void operator delete(void* p) { fn_00b2dfdc(p, 24); } };
C_00c61150::~C_00c61150() {}
struct C_00c81db0 : R { Arr m_8; virtual void k(); virtual ~C_00c81db0(); void operator delete(void* p) { fn_00b2dfdc(p, 24); } };
C_00c81db0::~C_00c81db0() {}
struct C_00c81eb0 : R { Arr m_8; virtual void k(); virtual ~C_00c81eb0(); void operator delete(void* p) { fn_00b2dfdc(p, 24); } };
C_00c81eb0::~C_00c81eb0() {}
