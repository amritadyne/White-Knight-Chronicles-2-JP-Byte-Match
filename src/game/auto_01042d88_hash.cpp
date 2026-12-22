#include "wkc2.h"

extern "C" {

int fn_0104965c(const void* a0, const char* lo, const char* hi) {
    unsigned int val = 0;
    for (; lo != hi; ++lo) val = ((val << 8) | (val >> 24)) + *lo;
    return val;
}

}
