/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[32];
};

struct Lists {
    char pad_2[16];
    void* heap;
    It** a;
    int* count;
    int* k;
};

struct Manager {
    Lists* m;
    char pad_3[2];
    u8 k;
};

extern Manager g_004af83c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004af83c(Value* args) {
    u8 i = fn_00041b4c(args++);
    int count = fn_00041b4c(args++);
    if (i >= 10) {
        return 0;
    }
    if (!g_004af83c_0.m->a) {
        return 0;
    }
    if (!g_004af83c_0.m->count) {
        return 0;
    }
    if (!g_004af83c_0.m->k) {
        return 0;
    }
    g_004af83c_0.m->a[i] = 0;
    g_004af83c_0.m->count[i] = 0;
    g_004af83c_0.m->k[i] = 0;
    if (!g_004af83c_0.m->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_004af83c_0.m->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    g_004af83c_0.m->count[i] = count;
    if (count) {
        u32 size = count * sizeof(It);
        g_004af83c_0.m->a[i] = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_004af83c_0.m->a[i], 0, size);
    }
    g_004af83c_0.k = i;
    return 1;
}
}
