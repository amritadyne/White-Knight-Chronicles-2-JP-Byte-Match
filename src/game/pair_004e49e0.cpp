#include "wkc2.h"
#include "wkc2_vmath.h"
struct P { int a, b; }; struct V { vf4 v; V() { } V(float x, float y, float z) { set(x, y, z); } void set(float x, float y, float z) { float* p = (float*)(u32)&v; p[0] = x; p[1] = y; p[2] = z; } }; struct T { char p[304]; V v; }; struct G { char q[8]; T* p; };
extern G* g_014fd470; extern "C" float fn_0003fa18(P*); 
extern "C" int fn_004e49e0(P* p) { float x = fn_0003fa18(p++); float y = fn_0003fa18(p++); float z = fn_0003fa18(p); V v; v.set(x, y, z); g_014fd470->p->v = v; return 1; }
