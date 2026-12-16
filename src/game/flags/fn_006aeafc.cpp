#include "wkc2.h"

extern "C" {

int fn_0004ff0c(int, int, int);
int fn_0004fff4(int, int, int);

int fn_006aeafc(int a0, int a1, int a2, int a3) {
    int t0;
    int t1;
    t0 = fn_0004ff0c((int)(a1), (int)(a2), (int)(a3));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        return (int)(1);
    }
    t1 = fn_0004fff4((int)(a1), (int)(a2), (int)(a3));
    return (int)((int)((u32)(t1) & 0xff));
}

}
