#include "wkc2.h"

extern "C" {


int fn_00041b4c(void* a0) {
    if ((int)(FIELD(u32, a0, 0)) != (int)(1)) {
        if ((int)(FIELD(u32, a0, 0)) != (int)(2)) {
            return (int)(0);
        }
        return (int)((int)(FIELD(float, a0, 4)));
    }
    return (int)((int)FIELD(u32, a0, 4));
}

}
