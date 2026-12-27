/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union B4 {
    int i;
    char c[4];
};

struct C4 {
    char a, b, c, d;
};

struct Record {
    char pad_1[94];
    C4 c;
};

struct Manager {
    int state;
};

extern Manager* g_0046580c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e7bc(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_0046580c(Value* args, int argc) {
    Record* r = stub_0045e7bc(g_0046580c_0);
    if (!r) {
        return 0;
    }
    B4 u;
    u.i = 0;
    char* c = u.c;
    c[0] = 0;
    c[1] = 0;
    c[2] = 0;
    c[3] = 0;
    for (int i = 0; i < argc; i++) {
        c[i] = fn_00041b4c(args++);
    }
    if (g_0046580c_0->state == 7) {
        r->c.a = c[0];
        r->c.b = c[1];
        r->c.c = c[2];
        r->c.d = c[3];
    }
    return 1;
}
}
