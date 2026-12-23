#include "wkc2.h"
extern "C" void fn_00b2e380(u32 n, void* p);
extern "C" void fn_00b2dfdc(void* p, u32 n);
static inline void rel(void* n, void* p) { if (n == 0) return; if (p == 0) return; fn_00b2e380((u32)n, (void*)p); }
static inline void rel2(void* n, u32 p) { if (n == 0) return; if (p == 0) return; fn_00b2e380((u32)n, (void*)p); }
static inline void rel3(u32 n, void* p) { if (n == 0) return; if (p == 0) return; fn_00b2e380((u32)n, (void*)p); }
static inline void rel4(void* n, int p) { if (n == 0) return; if (p == 0) return; fn_00b2e380((u32)n, (void*)p); }
struct Al { ~Al() {} };
struct Arr : Al { u32 m_p; void* m_n; ~Arr() { rel((void*)m_n, (void*)m_p); m_n = 0; m_p = 0; } };
struct R { virtual ~R() __asm__("fn_00b2e0b0"); int m_4; };
struct A_00c64fb8 : R { Arr m_8; virtual void k(); virtual ~A_00c64fb8() {} };
struct C_00c64fb8 : A_00c64fb8 { virtual void k(); virtual ~C_00c64fb8(); void operator delete(void* p) { fn_00b2dfdc(p, 16); } };
C_00c64fb8::~C_00c64fb8() {}
struct A_00c84e24 : R { Arr m_8; virtual void k(); virtual ~A_00c84e24() {} };
struct C_00c84e24 : A_00c84e24 { virtual void k(); virtual ~C_00c84e24(); void operator delete(void* p) { fn_00b2dfdc(p, 16); } };
C_00c84e24::~C_00c84e24() {}
