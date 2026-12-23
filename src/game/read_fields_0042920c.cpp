/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[8];
    float x;
    float y;
    float z;
    float w;
};

struct Manager {
    char pad_2[2376];
    Record* recs;
    char pad_3[2];
    u16 cur;
};

extern Manager* g_0042920c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0042920c(Value* args, int argc) {
    Record* r = &g_0042920c_0->recs[g_0042920c_0->cur];
    if (argc > 0) {
        r->x = fn_00041b4c(args++);
    }
    if (argc > 1) {
        r->y = fn_00041b4c(args++);
    }
    if (argc > 2) {
        r->z = fn_00041b4c(args++);
    }
    if (argc > 3) {
        r->w = fn_00041b4c(args++);
    }
    return 1;
}
}
