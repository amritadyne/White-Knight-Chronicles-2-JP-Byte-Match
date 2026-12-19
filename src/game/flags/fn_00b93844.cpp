#include "wkc2.h"

extern "C" {


int fn_00b93844(void* a0, u32 a1, int a2) {
    u32 v0;
    v0 = (u32)(FIELD(u32, a0, 0));
    if ((int)(a2) == (int)(0)) {
        FIELD(u32, a0, 0) = (u32)(v0 + -1);
        return (int)((int)a1);
    }
    if ((int)(FIELD(u8, v0, 0)) == (int)(0)) {
        return (int)(-1);
    }
    FIELD(void*, a0, 0) = (void*)((char*)v0 + 1);
    return (int)(FIELD(u8, v0, 0));
}

}
