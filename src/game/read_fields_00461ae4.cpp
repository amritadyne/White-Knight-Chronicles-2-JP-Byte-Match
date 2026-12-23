/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[46];
    u16 a;
    u16 b;
    u16 c;
    u8 d;
    u8 e;
    u8 f;
};

struct Manager {
    int state;
};

extern Manager* g_00461ae4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e7bc(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00461ae4(Value* args, int argc) {
    Record* r = stub_0045e7bc(g_00461ae4_0);
    if (!r) {
        return 0;
    }
    u16 x = fn_00041b4c(args++);
    u16 y = fn_00041b4c(args++);
    u8 z = fn_00041b4c(args++);
    u8 w = fn_00041b4c(args++);
    u16 u = argc > 4 ? fn_00041b4c(args++) : 0;
    u8 v = argc > 5 ? fn_00041b4c(args++) : 0;
    r->a = x;
    r->b = y;
    r->d = z;
    r->e = w;
    r->c = u;
    r->f = v;
    return 1;
}
}
