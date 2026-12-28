// Destructor of a counted object that owns three buffers of different types.
#include "wkc2.h"
extern "C" void fn_00bc3a10(void*);
template <class K> struct H { K* p; ~H() { if (p) fn_00bc3a10(p); p = 0; } };
extern "C" void fn_00bc3c50(void*, void*, int, int);
extern __thread void* tls;
struct Hd { void* v; u16 sz; };
struct B0 { virtual void k(); virtual ~B0() { } };
struct B : B0 { virtual ~B() { } };
struct obj_00bdb4d0 : B { u16 sz; u16 q; char c[80]; H<char> a; H<int> b; char d[12]; H<short> e; void operator delete(void* p) { fn_00bc3c50(tls, p, ((Hd*)p)->sz, 22); } virtual ~obj_00bdb4d0(); };
obj_00bdb4d0::~obj_00bdb4d0() { }
