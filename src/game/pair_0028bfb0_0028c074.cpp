#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" void fn_01056574(void*); inline void operator delete(void* p) { fn_01056574(p); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct F { virtual void a(); virtual ~F(); char p[92]; }; struct E { char p[1936]; F f[40]; }; struct Pp { char q[16]; E e[3]; }; struct A { Pp* p; };
extern "C" void fn_0028c074(A* a) { delete a->p; }
