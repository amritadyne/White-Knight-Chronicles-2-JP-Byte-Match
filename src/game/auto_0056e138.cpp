#include "wkc2.h"

extern "C" {

int fn_0055e9bc(int);

struct rec_0056e2b0 { char d[268]; };
struct arr_0056e2b0 { rec_0056e2b0 r[1]; };
rec_0056e2b0* fn_0056e2b0(arr_0056e2b0* a0, int a1) {
    int t0 = fn_0055e9bc(a1);
    if (t0 >= 0) return &a0->r[t0];
    return 0;
}

}
