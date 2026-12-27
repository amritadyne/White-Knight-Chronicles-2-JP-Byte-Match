/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[64];
    int v0;
    int v1;
    int v2;
    int v3;
    int v4;
    char pad_2[20];
};

struct Manager {
    char pad_3[32];
    Record* recs;
    char pad_4[4];
    int cur;
};

extern Manager* g_00437b68_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) bool stub_00436534(Manager* m, int k) {
    asm("");
    return (bool)1;
}
int fn_00437b68(Value* args, int argc) {
    Manager* m = g_00437b68_0;
    if (!stub_00436534(m, -1)) {
        return 0;
    }
    Record* r = &m->recs[m->cur];
    r->v0 = fn_00041b4c(args++);
    if (argc > 1) {
        r->v1 = fn_00041b4c(args++);
    }
    if (argc > 2) {
        r->v2 = fn_00041b4c(args++);
    }
    if (argc > 3) {
        r->v3 = fn_00041b4c(args++);
    }
    if (argc > 4) {
        r->v4 = fn_00041b4c(args++);
    }
    return 1;
}
}
