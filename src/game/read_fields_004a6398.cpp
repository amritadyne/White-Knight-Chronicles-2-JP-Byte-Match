/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct A {
    char pad_1[12];
};

struct B {
    char pad_2[16];
};

struct Manager {
    void* heap;
    int count;
    int cur;
    A* a;
    B* b;
};

extern Manager* g_004a6398_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004a6398(Value* args) {
    g_004a6398_0->count = fn_00041b4c(args);
    g_004a6398_0->cur = 0;
    g_004a6398_0->a = 0;
    g_004a6398_0->b = 0;
    if (!g_004a6398_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_004a6398_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (g_004a6398_0->count) {
        u32 size = g_004a6398_0->count * sizeof(A);
        g_004a6398_0->a = (A*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_004a6398_0->a, 0, size);
    }
    if (g_004a6398_0->count) {
        u32 size = g_004a6398_0->count * sizeof(B);
        g_004a6398_0->b = (B*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_004a6398_0->b, 0, size);
    }
    return 1;
}
}
