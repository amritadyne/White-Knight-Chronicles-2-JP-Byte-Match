/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct Obj {
    char* a;
    u16 b;
    u16 c;
};

struct Manager {
    char pad_1[16];
    Obj* o;
    void* heap;
};

extern Manager* g_0047c624_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0047c624(Value* args) {
    if (!g_0047c624_0->o) {
        return 0;
    }
    g_0047c624_0->o->a = 0;
    g_0047c624_0->o->b = 0;
    g_0047c624_0->o->c = 0;
    if (!g_0047c624_0->heap) {
        return 0;
    }
    if (!fn_0037a3c4(g_0047c624_0->heap, 1)) {
        return 0;
    }
    char* x = fn_00041bd0(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args);
    g_0047c624_0->o->a = x;
    g_0047c624_0->o->b = y;
    g_0047c624_0->o->c = z;
    return 1;
}
}
