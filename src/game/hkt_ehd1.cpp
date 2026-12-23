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
struct A_00c74ee0 : R { Arr m_8; virtual void k(); virtual ~A_00c74ee0() {} };
struct B_00c74ee0 : A_00c74ee0 { virtual void k(); virtual ~B_00c74ee0() {} };
struct C_00c74ee0 : B_00c74ee0 { virtual void k(); virtual ~C_00c74ee0(); void operator delete(void* p) { fn_00b2dfdc(p, 64); } };
C_00c74ee0::~C_00c74ee0() {}
struct A_00c7cfc8 : R { Arr m_8; virtual void k(); virtual ~A_00c7cfc8() {} };
struct B_00c7cfc8 : A_00c7cfc8 { virtual void k(); virtual ~B_00c7cfc8() {} };
struct C_00c7cfc8 : B_00c7cfc8 { virtual void k(); virtual ~C_00c7cfc8(); void operator delete(void* p) { fn_00b2dfdc(p, 16); } };
C_00c7cfc8::~C_00c7cfc8() {}
struct A_00c7d59c : R { Arr m_8; virtual void k(); virtual ~A_00c7d59c() {} };
struct B_00c7d59c : A_00c7d59c { virtual void k(); virtual ~B_00c7d59c() {} };
struct C_00c7d59c : B_00c7d59c { virtual void k(); virtual ~C_00c7d59c(); void operator delete(void* p) { fn_00b2dfdc(p, 16); } };
C_00c7d59c::~C_00c7d59c() {}
struct A_00c7d748 : R { Arr m_8; virtual void k(); virtual ~A_00c7d748() {} };
struct B_00c7d748 : A_00c7d748 { virtual void k(); virtual ~B_00c7d748() {} };
struct C_00c7d748 : B_00c7d748 { virtual void k(); virtual ~C_00c7d748(); void operator delete(void* p) { fn_00b2dfdc(p, 16); } };
C_00c7d748::~C_00c7d748() {}
struct A_00c8018c : R { Arr m_8; virtual void k(); virtual ~A_00c8018c() {} };
struct B_00c8018c : A_00c8018c { virtual void k(); virtual ~B_00c8018c() {} };
struct C_00c8018c : B_00c8018c { virtual void k(); virtual ~C_00c8018c(); void operator delete(void* p) { fn_00b2dfdc(p, 224); } };
C_00c8018c::~C_00c8018c() {}
