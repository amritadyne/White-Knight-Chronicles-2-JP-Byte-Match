#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<1>;
extern "C" void stub_any();
extern "C" void fn_00b2f4a0(void*);
extern "C" void fn_00bc8c40(void*, void*, u32);
extern "C" void fn_00bcc170(void*);
struct RefBase { ~RefBase() {} };
struct RefArr { void* p; ~RefArr() { if (p) { fn_00b2f4a0(p); p = 0; } } };
struct RefItem { int k; RefArr a; };
static inline void ref_dec(volatile int* n) { --*n; }
static inline int ref_get(volatile int* n) { return *n; }
struct RefBlock : RefBase { int n; RefItem e[2]; void operator delete(void* p) { fn_00bc8c40(0, p, 20); } int release() { ref_dec(&n); return ref_get(&n); } };
struct Ref { RefBlock* p; void free() { if (p) { if (p->release() == 0) delete p; p = 0; } } ~Ref() { free(); } };
struct Bz { char p[28828]; virtual ~Bz() __asm__("fn_00bcc170"); virtual void k(); };
struct D_0093d01c : Bz { Ref r; virtual ~D_0093d01c(); virtual void k(); };
D_0093d01c::~D_0093d01c() { }
struct D_0093d130 : Bz { Ref r; virtual ~D_0093d130(); virtual void k(); };
D_0093d130::~D_0093d130() { }
