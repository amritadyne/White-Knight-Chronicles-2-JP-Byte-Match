/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct V8 {
    Any v[8];
};

struct Record {
    char pad_1[60];
    union {
        V8 p1;
        struct {
            char k[24];
            V8 q;
        };
    };
};

struct Manager {
    int state;
};

extern Manager* g_00460e3c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e7bc(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00460e3c(Value* args) {
    Record* r = stub_0045e7bc(g_00460e3c_0);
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
    V8* d = 0;
    switch (g_00460e3c_0->state) {
    case 6:
        d = &r->q;
        break;
    case 7:
        d = &r->p1;
        break;
    }
    if (d) {
        d->v[0].i = x0;
        d->v[1].i = x1;
        d->v[2].i = x2;
        d->v[3].i = x3;
        d->v[4].i = x4;
        d->v[5].i = x5;
        d->v[6].i = x6;
        d->v[7].i = x7;
    }
    return 1;
}
}
