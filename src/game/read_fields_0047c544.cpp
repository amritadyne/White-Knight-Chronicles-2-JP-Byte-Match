/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Obj {
    char pad_1[8];
    int a;
    u16 b;
    u16 c;
};

struct Manager {
    char pad_2[16];
    Obj* o;
    void* heap;
};

extern "C" void* fn_0037a3c4(void*, int);
extern Manager* g_0047c544_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0047c544(Value* args) {
    if (g_0047c544_0->o) {
        g_0047c544_0->o->a = 0;
        g_0047c544_0->o->b = 0;
        g_0047c544_0->o->c = 0;
        if (g_0047c544_0->heap && fn_0037a3c4(g_0047c544_0->heap, 1)) {
            int x = fn_00041b4c(args++);
            int y = fn_00041b4c(args);
            g_0047c544_0->o->c = y;
            g_0047c544_0->o->b = x;
            return 1;
        }
    }
    return 0;
}
}
