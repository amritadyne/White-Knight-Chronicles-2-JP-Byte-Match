/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct Obj {
    char pad_1[24];
    char* a;
    char* b;
    char* c;
};

struct Manager {
    char pad_2[4];
    Obj* o;
    void* heap;
};

extern Manager* g_004b30f0_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004b30f0(Value* args, int argc) {
    if (!fn_0037a3c4(g_004b30f0_0->heap, 1)) {
        return 0;
    }
    g_004b30f0_0->o->a = fn_00041bd0(args++);
    g_004b30f0_0->o->b = fn_00041bd0(args++);
    if (argc == 3) {
        g_004b30f0_0->o->c = fn_00041bd0(args);
    }
    return 1;
}
}
