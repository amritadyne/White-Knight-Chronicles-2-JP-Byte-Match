/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    char c[4];
};

struct Ob {
    int a, b, c, d;
    void clr() {
        a = 0;
        b = 0;
        c = 0;
        d = 0;
    }
};

struct Manager {
    char pad_1[312];
    void* heap;
    Ob* o;
};

extern Manager* g_004796f0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
}

extern "C" {
int fn_004796f0(Value* args) {
    if (!g_004796f0_0->heap) {
        return 0;
    }
    g_004796f0_0->o = 0;
    void* heap_ptr = fn_0037a39c(g_004796f0_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (!fn_0037a3c4(g_004796f0_0->heap, 1)) {
        return 0;
    }
    g_004796f0_0->o = (Ob*)fn_00031c3c(heap_ptr, 16, 16, 0);
    g_004796f0_0->o->a = 0;
    g_004796f0_0->o->b = 0;
    g_004796f0_0->o->c = 0;
    g_004796f0_0->o->d = 0;
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args);
    g_004796f0_0->o->a = x;
    g_004796f0_0->o->b = y;
    g_004796f0_0->o->c = 0;
    g_004796f0_0->o->d = 0;
    return 1;
}
}
