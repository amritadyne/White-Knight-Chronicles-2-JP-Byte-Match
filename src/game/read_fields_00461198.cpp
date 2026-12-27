/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char a;
    u16 b;
};

struct Record {
    char pad_1[80];
};

struct Manager {
    u32 state;
};

extern Manager* g_00461198_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) Record* stub_0045e7bc(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_00461198(Value* args) {
    Record* r = stub_0045e7bc(g_00461198_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args);
    Sub* size = 0;
    switch (g_00461198_0->state) {
    case 4:
        size = (Sub*)((char*)r + 82);
        break;
    case 5:
    case 6:
        size = (Sub*)((char*)r + 80);
        break;
    }
    if (size) {
        size->a = x;
        size->b = y;
    }
    return 1;
}
}
