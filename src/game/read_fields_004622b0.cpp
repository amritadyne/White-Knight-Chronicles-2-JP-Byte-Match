/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[8];
    u8 a;
    u8 b;
    u16 c;
    char pad_2[12];
    u8 d;
};

struct Manager {
    int state;
};

extern Manager* g_004622b0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_0045e48c(Manager* m) {
    asm("");
    return (bool)1;
}
static __attribute__((noinline, pure)) Record* stub_0045e890(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_004622b0(Value* args, int argc) {
    if (!stub_0045e48c(g_004622b0_0)) {
        return 0;
    }
    Record* r = stub_0045e890(g_004622b0_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int c = 0;
    if (argc > 2) {
        c = fn_00041b4c(args++);
    }
    int d;
    if (argc > 3) {
        d = 0;
        if (g_004622b0_0->state == 10) {
            d = c;
            c = fn_00041b4c(args++);
        }
    } else {
        d = c;
    }
    r->a = x;
    r->b = y;
    if (g_004622b0_0->state == 10) {
        r->d = d;
    }
    r->c = c;
    return 1;
}
}
