/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[51];
    u8 a;
    u8 b;
    char pad_2[33];
    u8 c;
};

struct Manager {
    int state;
};

extern Manager* g_00460438_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00460438(Value* args, int argc) {
    Record* r = stub_0045e6f8(g_00460438_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = argc > 2 ? fn_00041b4c(args) : 0;
    r->a = x;
    r->b = y;
    switch (g_00460438_0->state) {
    case 13:
        r->c = z;
    }
    return 1;
}
}
