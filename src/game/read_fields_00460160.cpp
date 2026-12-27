/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[36];
    u8 v[9];
    char pad_2[8];
    u8 w[3];
};

struct Manager {
    int state;
};

extern Manager* g_00460160_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00460160(Value* args, int argc) {
    Record* r = stub_0045e6f8(g_00460160_0);
    if (!r) {
        return 0;
    }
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
    int y = 0;
    if (argc > 10) {
        y = fn_00041b4c(args++);
    }
    int z = 0;
    if (argc > 11) {
        z = fn_00041b4c(args++);
    }
    r->v[0] = x0;
    r->v[1] = x1;
    r->v[2] = x2;
    r->v[3] = x3;
    r->v[4] = x4;
    r->v[5] = x5;
    r->v[6] = x6;
    r->v[7] = x7;
    r->v[8] = x8;
    r->w[0] = x9;
    r->w[1] = y;
    r->w[2] = z;
    return 1;
}
}
