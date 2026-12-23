/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    int a, b, c;
};

struct Record {
    char pad_1[8];
    P v[9];
};

struct Manager {
    char pad_2[64];
    int cur;
    Record* recs;
};

extern Manager* g_00448964_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00448964(Value* args, int argc) {
    if (!g_00448964_0->recs) {
        return 0;
    }
    int c = g_00448964_0->cur;
    P* p = g_00448964_0->recs[c].v;
    u32 m = argc;
    for (u32 i = 0; i != m; i++) {
        p->a = fn_00041b4c(args++);
        p++;
    }
    return 1;
}
}
