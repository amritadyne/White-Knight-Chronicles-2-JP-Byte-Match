#include "wkc2.h"
#include "wkc2_vmath.h"
struct P { int a, b; }; struct V { vf4 v; V() { } V(float x, float y, float z) { set(x, y, z); } void set(float x, float y, float z) { float* p = (float*)(u32)&v; p[0] = x; p[1] = y; p[2] = z; } }; struct T { char p[80]; V v; }; struct G { char q[24]; T* p; };
extern G* g_014fae3c; extern "C" float fn_0003fa18(P*); 
extern "C" int fn_004e62fc(P* p) { float x = fn_0003fa18(p++); float y = fn_0003fa18(p++); float z = fn_0003fa18(p); V v; v.set(x, y, z); g_014fae3c->p->v = v; return 1; }
