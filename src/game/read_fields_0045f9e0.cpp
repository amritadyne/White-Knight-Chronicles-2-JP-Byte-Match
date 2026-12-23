/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub4 {
    u8 a, b, c, d;
    void set(int x, int y, int z, int w) {
        a = x;
        b = y;
        c = z;
        d = w;
    }
};

struct Record {
    char pad_1[4];
    int size;
};

struct Manager {
    u32 state;
};

extern Manager* g_0045f9e0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_0045f9e0(Value* args) {
    Record* r = stub_0045e6f8(g_0045f9e0_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args);
    Sub4* size = 0;
    switch (g_0045f9e0_0->state) {
    case 12:
    case 13:
        size = (Sub4*)((char*)r + 60);
        break;
    case 14:
        size = (Sub4*)((char*)r + 74);
        break;
    }
    if (size) {
        size->set(x, y, z, w);
    }
    return 1;
}
}
