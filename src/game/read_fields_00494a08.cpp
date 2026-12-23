/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[28];
    int v[12];
    char pad_2[76];
};

struct Manager {
    char pad_3[28];
    int ok;
    Record* recs;
    int count;
    int cur;
};

extern Manager* g_00494a08_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00494a08(Value* args) {
    if (!g_00494a08_0->ok) {
        return 0;
    }
    if (!g_00494a08_0->recs) {
        return 0;
    }
    if (!g_00494a08_0->count) {
        return 0;
    }
    Record* r = &g_00494a08_0->recs[g_00494a08_0->cur];
    int x0 = fn_00041b4c(args++);
    int x1 = fn_00041b4c(args++);
    int x2 = fn_00041b4c(args++);
    int x3 = fn_00041b4c(args++);
    int x4 = fn_00041b4c(args++);
    int x5 = fn_00041b4c(args++);
    int x6 = fn_00041b4c(args++);
    int x7 = fn_00041b4c(args++);
    int x8 = fn_00041b4c(args++);
    int x9 = fn_00041b4c(args++);
    int x10 = fn_00041b4c(args++);
    int x11 = fn_00041b4c(args++);
    r->v[0] = x0;
    r->v[1] = x1;
    r->v[2] = x2;
    r->v[3] = x3;
    r->v[4] = x4;
    r->v[5] = x5;
    r->v[6] = x6;
    r->v[7] = x7;
    r->v[8] = x8;
    r->v[9] = x9;
    r->v[10] = x10;
    r->v[11] = x11;
    return 1;
}
}
