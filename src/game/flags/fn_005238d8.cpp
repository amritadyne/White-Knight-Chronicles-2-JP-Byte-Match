#include "wkc2.h"

extern "C" {

float fn_00041b94(void*);

struct unk_005238d8_a2 {
    u32 f_0;
};
int fn_005238d8(int a0, int a1, unk_005238d8_a2* a2) {
    float t0;
    u32 v0;
    int v1;
    int v13;
    v0 = (u32)(a2->f_0);
    v13 = (int)(a0);
    for (v1 = 0; v1 < 3; v1++) {
        t0 = fn_00041b94((void*)(v13));
        FIELD(float, (char*)v0 + (int)(v1) * 4, 6500) = t0;
        v13 = (int)((char*)v13 + 8);
    }
    return (int)(0);
}

}
