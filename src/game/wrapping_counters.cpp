// Counters that start again at 0 after 511.
#include "wkc2.h"

struct counters {
    char pad_0[24];
    short c18, c1a, c1c, c1e, c20, c22;
};

extern "C" {

short fn_003708c4(counters* a0) {
    if (++a0->c18 > 511) a0->c18 = 0;
    return a0->c18;
}

short fn_003708f4(counters* a0) {
    if (++a0->c1a > 511) a0->c1a = 0;
    return a0->c1a;
}

short fn_00370924(counters* a0) {
    if (++a0->c20 > 511) a0->c20 = 0;
    return a0->c20;
}

short fn_00370954(counters* a0) {
    if (++a0->c22 > 511) a0->c22 = 0;
    return a0->c22;
}

}
