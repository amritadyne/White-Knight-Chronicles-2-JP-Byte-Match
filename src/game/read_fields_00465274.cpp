/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"


struct Value {
    int type, value;
};

struct C {
    u8 v[4];
};

struct Record {
    char pad_1[58];
    u8 a[4];
    char pad_2[14];
    u8 b[4];
};

struct Manager {
    int state;
};

extern Manager* g_00465274_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00465274(Value* args, int argc) {
    Record* r = stub_0045e6f8(g_00465274_0);
    if (!r) {
        return 0;
    }
    C c = {{0}};
    c.v[0] = 0;
    c.v[1] = 0;
    c.v[2] = 0;
    c.v[3] = 0;
    for (int i = 0; i < argc; i++) {
        if (i + 1 <= argc) {
            c.v[i] = fn_00041b4c(args++);
        }
    }
    C* d = 0;
    switch (g_00465274_0->state) {
    case 13:
        d = (C*)r->b;
        break;
    case 14:
        d = (C*)r->a;
        break;
    }
    if (d) {
        d->v[0] = c.v[0];
        d->v[1] = c.v[1];
        d->v[2] = c.v[2];
        d->v[3] = c.v[3];
    }
    return 1;
}
}
