// Destructor of an object with three owned buffers, a sized block and two interfaces.
#include "wkc2.h"
extern "C" { void fn_00bc3740(void*); void fn_00bc3490(void*, u32); }
struct Ar { u32 a; char* b; ~Ar() { close(); } void close() { char* y = b; u32 x = a; if (y && x) fn_00bc3490(y, (u32)x); b = 0; a = 0; } };
template <class K> struct H { K* p; ~H() { if (p) { fn_00bc3740(p); p = 0; } } };
struct V1 { virtual void k1();  ~V1() { } };
struct V2 { virtual void k2();  ~V2() { } };
struct V3 { virtual void k3();  ~V3() { } };
struct V4 { virtual void k4();  ~V4() { } };
struct N3 : V3 { H<char> q;  ~N3() { } };
struct N4 : V4 { H<short> q;  ~N4() { } };
struct obj_00c1691c { char c[20]; Ar a; char d[16]; H<int> h; V1 x; V2 y; N3 z; N4 w; ~obj_00c1691c(); };
obj_00c1691c::~obj_00c1691c() { }
