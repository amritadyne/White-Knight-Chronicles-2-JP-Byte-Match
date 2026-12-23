/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

// Unused: the order of two operands follows the number of declarations.
extern int unused_0, unused_1, unused_2, unused_3, unused_4, unused_5, unused_6, unused_7, unused_8, unused_9, unused_10, unused_11, unused_12, unused_13;

extern int zz_z0;
extern int zz_z1;
extern int zz_z2;
extern int zz_z3;
extern int zz_z4;
extern int zz_z5;
extern int zz_z6;
extern int zz_z7;
extern int zz_z8;
extern int zz_z9;
extern int zz_z10;
extern int zz_z11;
extern int zz_z12;
extern int zz_z13;
struct Value {
    int type, value;
};

struct Record {
    char pad_1[12];
    u16 sum;
    u16 v[5];
};

struct Manager {
    char pad_2[8];
    int cur;
    Record* recs;
};

extern Manager* g_004aac08_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004aac08(Value* args) {
    if (!g_004aac08_0->recs) {
        return 0;
    }
    Record* r = &g_004aac08_0->recs[g_004aac08_0->cur];
    for (int i = 0; i < 5; i++) {
        r->v[i] = fn_00041b4c(args++);
        r->sum += r->v[i];
    }
    return 1;
}
}
