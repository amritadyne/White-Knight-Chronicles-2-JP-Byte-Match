#include "wkc2.h"
extern "C" {  void fn_00bc3750(void*); }
static inline int inc(volatile int* c) { ++*c; return *c; } static inline int dec(volatile int* c) { --*c; return *c; } struct O { virtual ~O(); volatile int n; }; struct Rp { O* p; Rp() : p(0) {} ~Rp() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } };
struct Qh { void* p; ~Qh() { if (p) { fn_00bc3750(p); p = 0; } } }; struct Hn { char p[16]; Qh h; Hn() __asm__("fn_00bc3810"); };
struct El { u32 k0; Rp r; Hn a, b; };
struct H3 { char p[20]; H3() __asm__("fn_00bc3830"); };
struct D_00067b3c { El e[6]; Rp r; H3 h; D_00067b3c(); };
D_00067b3c::D_00067b3c() {}
