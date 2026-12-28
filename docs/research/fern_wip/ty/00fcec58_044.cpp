// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct V { float x, y, z, w; void set(const V& o) { x = o.x; y = o.y; z = o.z; w = o.w; } }; struct R3 { V a, b, c; R3& operator=(const R3& o) { a = o.a; b = o.b; c = o.c; return *this; } }; struct M2 { R3 r; V t; };
struct Mc { V c[4]; }; 
extern "C" void fn_00fcec58(const Mc& s, Mc& d) { const V* p = s.c; V* q = d.c; *q++ = *p++; *q++ = *p++; *q++ = *p++; *q = *p; }
