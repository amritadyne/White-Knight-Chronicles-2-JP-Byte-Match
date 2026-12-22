#include "wkc2.h"

extern "C" {

int fn_0102b2c0(const void* a0, const unsigned short* lo, const unsigned short* hi) {
    unsigned int val = 0;
    for (; lo != hi; ++lo) val = ((val << 8) | (val >> 24)) + *lo;
    return val;
}

}
