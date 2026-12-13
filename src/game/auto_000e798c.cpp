#include "wkc2.h"

extern "C" {

int fn_000e937c(int);

int fn_000e81c8(int a0) {
    int t0;
    t0 = fn_000e937c((int)(a0));
    return t0 & ((t0 - 1 | t0) >> 31);
}

}
