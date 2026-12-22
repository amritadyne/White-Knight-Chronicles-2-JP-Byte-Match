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
struct A_00c74fac : R { Arr m_8; virtual void k(); virtual ~A_00c74fac() {} };
struct B_00c74fac : A_00c74fac { virtual void k(); virtual ~B_00c74fac() {} };
struct C_00c74fac : B_00c74fac { virtual void k(); virtual ~C_00c74fac(); void operator delete(void* p) { fn_00b2dfdc(p, 4); } };
C_00c74fac::~C_00c74fac() {}
struct A_00c7cee8 : R { Arr m_8; virtual void k(); virtual ~A_00c7cee8() {} };
struct B_00c7cee8 : A_00c7cee8 { virtual void k(); virtual ~B_00c7cee8() {} };
struct C_00c7cee8 : B_00c7cee8 { virtual void k(); virtual ~C_00c7cee8(); void operator delete(void* p) { fn_00b2dfdc(p, 4); } };
C_00c7cee8::~C_00c7cee8() {}
struct A_00c7d668 : R { Arr m_8; virtual void k(); virtual ~A_00c7d668() {} };
struct B_00c7d668 : A_00c7d668 { virtual void k(); virtual ~B_00c7d668() {} };
struct C_00c7d668 : B_00c7d668 { virtual void k(); virtual ~C_00c7d668(); void operator delete(void* p) { fn_00b2dfdc(p, 4); } };
C_00c7d668::~C_00c7d668() {}
struct A_00c7d814 : R { Arr m_8; virtual void k(); virtual ~A_00c7d814() {} };
struct B_00c7d814 : A_00c7d814 { virtual void k(); virtual ~B_00c7d814() {} };
struct C_00c7d814 : B_00c7d814 { virtual void k(); virtual ~C_00c7d814(); void operator delete(void* p) { fn_00b2dfdc(p, 4); } };
C_00c7d814::~C_00c7d814() {}
struct A_00c800ac : R { Arr m_8; virtual void k(); virtual ~A_00c800ac() {} };
struct B_00c800ac : A_00c800ac { virtual void k(); virtual ~B_00c800ac() {} };
struct C_00c800ac : B_00c800ac { virtual void k(); virtual ~C_00c800ac(); void operator delete(void* p) { fn_00b2dfdc(p, 4); } };
C_00c800ac::~C_00c800ac() {}
