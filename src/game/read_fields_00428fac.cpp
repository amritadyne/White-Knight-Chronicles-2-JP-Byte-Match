/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Record {
    char pad_1[4];
    int a;
    Any b;
    char pad_2[12];
};

struct Manager {
    char pad_3[2388];
    Record* recs;
    char pad_4[2];
    u16 cur;
};

extern Manager* g_00428fac_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00428fac(Value* args, int argc) {
    if ((u32)(argc - 1) > 1) {
        return 0;
    }
    int v = fn_00041b4c(args++);
    *(int*)&g_00428fac_0->recs[g_00428fac_0->cur].a = v;
    if (argc > 1) {
        g_00428fac_0->recs[g_00428fac_0->cur].b.i = fn_00041b4c(args);
    }
    return 1;
}
}
