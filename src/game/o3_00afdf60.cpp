extern "C" void stub_any();
#include "wkc2.h"
struct V_00afdf60 { float x, y; int z; float u, v; };
void f_00afdf60(V_00afdf60* p, float x, float y, float w, float h, float u, float v, float du, float dv, float sx, float sy) { x = sx * -0.5f + x; y = sy * -0.5f + y; w = sx + w; h = sy + h; p[0].x = x; p[0].y = y; p[0].z = 0; p[0].u = u; p[0].v = v; p[1].x = x + w; p[1].y = y; p[1].z = 0; p[1].u = u + du; p[1].v = v; p[2].x = x; p[2].y = y + h; p[2].z = 0; p[2].u = u; p[2].v = v + dv; p[3].x = x + w; p[3].y = y + h; p[3].z = 0; p[3].u = u + du; p[3].v = v + dv; }
// as ._Z10f_00afdf60P10V_00afdf60ffffffffff 00afdf60
