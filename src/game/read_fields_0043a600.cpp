/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct O {
    char pad_1[12];
    u32 a;
    u32 b;
    u32 c;
};

extern "C" u32 fn_000343e0(void*, char*, int, int, int);
struct Manager {
    char pad_2[4];
    O* o;
    void* heap;
};

extern Manager* g_0043a600_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0043a600(Value* args, int argc) {
    if (!g_0043a600_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a3c4(g_0043a600_0->heap, 1);
    if (!heap_ptr) {
        return 0;
    }
    char* size = fn_00041bd0(args++);
    char* t = fn_00041bd0(args++);
    char* u = 0;
    if (argc == 3) {
        u = fn_00041bd0(args++);
    }
    g_0043a600_0->o->a = fn_000343e0(heap_ptr, size, 0, 0, 0);
    g_0043a600_0->o->b = fn_000343e0(heap_ptr, t, 0, 0, 0);
    g_0043a600_0->o->c = fn_000343e0(heap_ptr, u, 0, 0, 0);
    return 1;
}
}
