/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub8 {
    u8 a, b, c, d, e, f, g, heap_ptr;
};

struct Record {
    char pad_1[4];
    int size;
};

struct Manager {
    u32 state;
};

extern Manager* g_0045f7a0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline, pure)) Record* stub_0045e6f8(Manager* m) {
    asm("");
    return (Record*)1;
}
int fn_0045f7a0(Value* args) {
    Record* r = stub_0045e6f8(g_0045f7a0_0);
    if (!r) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args);
    Sub8* size = 0;
    switch (g_0045f7a0_0->state) {
    case 12:
    case 13:
        size = (Sub8*)((char*)r + 68);
        break;
    case 14:
        size = (Sub8*)((char*)r + 78);
        break;
    }
    if (size) {
        size->a = x;
        size->b = y;
        size->c = z;
        size->d = w;
        size->e = 0;
        size->f = 0;
        size->g = 0;
        size->heap_ptr = 0;
    }
    return 1;
}
}
