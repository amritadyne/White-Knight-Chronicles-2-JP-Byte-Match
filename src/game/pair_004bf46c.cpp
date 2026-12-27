#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
struct v3 { float x, y, z; v3() {} v3(float a, float b, float c) : x(a), y(b), z(c) {} v3(const v3& o) : x(o.x), y(o.y), z(o.z) {} v3& operator=(const v3& o) { x = o.x; y = o.y; z = o.z; return *this; } void set(float a, float b, float c) { x = a; y = b; z = c; } };
struct v4 { float x, y, z, w; v4() {} v4(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} v4(const v4& o) : x(o.x), y(o.y), z(o.z), w(o.w) {} v4& operator=(const v4& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };
struct Q { char p[1480]; u64 a : 39, f : 1, b : 24; }; struct G { char p0[44]; Q* q; char r[68]; void* p; }; extern G* g_004bf46c_0; extern "C" void fn_00bc75c0(void*); extern "C" void fn_00bc75d0(void*);
extern "C" void fn_004bf46c() { G* g = g_004bf46c_0; if (!g->p) return; if (g->q && (int)g->q->f) fn_00bc75d0(g->p); else fn_00bc75c0(g->p); }
