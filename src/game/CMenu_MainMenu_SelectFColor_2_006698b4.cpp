// Hand-written: constructor over three 76-byte members; the base class's
// destructor (its vtable) is the landing pad.
#include "wkc2.h"

extern "C" { void fn_00046278(void*); extern char g_006698b4_0[]; extern char g_006698b4_1[]; }

struct base_006698b4 {
    char* vt;
    __attribute__((always_inline)) base_006698b4() {}
    __attribute__((always_inline)) ~base_006698b4() { vt = g_006698b4_1; }
    static void* operator new(__SIZE_TYPE__, void* p) { return p; }
};
struct obj_006698b4 : base_006698b4 {
    char q[32];
    int f24;
    char m[3][76];
    char z[80];
    bool f;
    __attribute__((always_inline)) obj_006698b4() {
        vt = g_006698b4_0;
        f24 = 0;
        for (int i = 0; i < 3; i++) fn_00046278(m[i]);
        f = false;
    }
};
extern "C" void fn_006698b4(void* p) { new (p) obj_006698b4; }
