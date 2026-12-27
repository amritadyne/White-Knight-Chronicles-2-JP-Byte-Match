#include "wkc2.h"


extern "C" {

void fn_00bc2ea0(void*);
void fn_00bc2eb0(void*);
void fn_00bc2ec0(void*);
void fn_00bc2ed0(void*);

struct unk_0009b3e8_gm774c_1;
struct unk_0009b3e8_gm774c;
struct unk_0009b3e8_gm774c_1 {
    char pad_0[1];
    u8 f_1;
};
struct unk_0009b3e8_gm774c {
    char pad_0[1];
    u8 f_1;
    char pad_2[14];
    vec v;
};
unk_0009b3e8_gm774c g_0009b3e8_0;
void fn_0009b3e8(int a0, int a1) {
    if (!((int)(a0) != (int)(1))) {
        if ((int)(a1) != (int)(65535)) {
            return;
        }
        fn_00bc2ea0((void*)((&g_0009b3e8_0)));
        fn_00bc2eb0((void*)((&(&g_0009b3e8_0)->f_1)));
        { union { float f[4]; vec v; } u; u.f[0] = 0; u.f[1] = 1.0f; u.f[2] = 0; u.f[3] = 0; (&g_0009b3e8_0)->v = u.v; }
    } else {
        if ((int)(a0) == (int)(0)) {
            if ((int)(a1) != (int)(65535)) {
                return;
            }
            fn_00bc2ec0((void*)((&(&g_0009b3e8_0)->f_1)));
            fn_00bc2ed0((void*)((&g_0009b3e8_0)));
            return;
        }
        return;
    }
}

}

