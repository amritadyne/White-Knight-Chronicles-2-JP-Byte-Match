/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct R24 {
    char pad_1[8];
    u8 v[14];
    char pad_2[2];
};

struct R12 {
    char pad_3[8];
    u8 count;
    char pad_4[3];
};

struct Manager {
    char pad_5[44];
    R24* recs;
    char pad_6[4];
    R12* sets;
    char pad_7[8];
    int cur;
    int cs;
};

extern Manager* g_00422c48_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00421d20(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_00422c48(Value* args) {
    if (!stub_00421d20(g_00422c48_0)) {
        return 0;
    }
    R24* r = &g_00422c48_0->recs[g_00422c48_0->cur];
    r->v[0] = fn_00041b4c(args++);
    r->v[1] = fn_00041b4c(args++);
    r->v[2] = fn_00041b4c(args++);
    r->v[3] = fn_00041b4c(args++);
    r->v[4] = fn_00041b4c(args++);
    r->v[5] = fn_00041b4c(args++);
    r->v[6] = fn_00041b4c(args++);
    r->v[7] = fn_00041b4c(args++);
    r->v[8] = fn_00041b4c(args++);
    r->v[9] = fn_00041b4c(args++);
    r->v[10] = fn_00041b4c(args++);
    r->v[11] = fn_00041b4c(args++);
    r->v[12] = fn_00041b4c(args++);
    r->v[13] = fn_00041b4c(args++);
    g_00422c48_0->sets[g_00422c48_0->cs].count++;
    g_00422c48_0->cur++;
    return 1;
}
}
