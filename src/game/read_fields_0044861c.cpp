/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    int a, b;
};

struct Record {
    char pad_1[8];
    P w[12];
    P v[1];
    char pad_2[4];
};

struct Manager {
    char pad_3[64];
    int cur;
    Record* recs;
    char pad_4[16];
    int k;
};

extern Manager* g_0044861c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0044861c(Value* args) {
    if (!g_0044861c_0->recs) {
        return 0;
    }
    Record* r = &g_0044861c_0->recs[g_0044861c_0->cur];
    r->v[g_0044861c_0->k].a = fn_00041b4c(args++);
    r->v[g_0044861c_0->k].b = fn_00041b4c(args);
    g_0044861c_0->k++;
    return 1;
}
}
