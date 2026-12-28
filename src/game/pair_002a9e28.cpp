#include "wkc2.h"
struct C { float r, g, b, a; C(float x, float y, float z, float w) { r = x; g = y; b = z; a = w; } C() {} }; struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void z(int, C); }; struct G { u32 z; V* v; }; extern "C" extern G g_002a9e28_0;
extern "C" {
extern "C" void fn_002a9e28() { V* v = g_002a9e28_0.v; if (v) { v->z(0, C(0, 0, 0, 1.0f)); } }
}
