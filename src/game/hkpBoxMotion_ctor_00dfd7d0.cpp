#include "wkc2.h"

extern "C" {

void fn_00dfd134(void*, const void*, const void*, int);
extern char g_00dfd7d0_0[];
struct hkVector4 {
    vec m_quad;
    void setAll(float a) { float* f = (float*)&m_quad; f[3] = a; f[0] = a; f[1] = a; f[2] = a; }
    void set(float x, float y, float z, float w) { float* f = (float*)&m_quad; f[0] = x; f[1] = y; f[2] = z; f[3] = w; }
};
struct mot { void* vt; char pad_4[4]; u8 m_type; char pad_9[183]; hkVector4 m_inertia; };
void fn_00dfd7d0(mot* a0, const void* a1, const void* a2) {
    fn_00dfd134(a0, a1, a2, 0);
    union { vec v; float f[4]; } t;
    a0->vt = g_00dfd7d0_0;
    t.f[0] = 1.0f; t.f[1] = 1.0f; t.f[2] = 1.0f; t.f[3] = 1.0f;
    a0->m_inertia.m_quad = t.v;
    a0->m_type = 3;
}

}
