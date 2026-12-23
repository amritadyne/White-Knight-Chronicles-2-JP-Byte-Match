/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C"

    extern "C" void*
    fn_00031c3c(void*, u32, int, int);
static inline void* get(void* heap_ptr, u32 size) {
    if (size == 0) {
        return 0;
    }
    return fn_00031c3c(heap_ptr, size, 16, 0);
}
struct Record {
    char pad_1[4];
    int a;
    int* list;
    int count;
    char pad_2[28];
};

struct Manager {
    char pad_3[8];
    void* heap;
    Record* recs;
    char pad_4[4];
    int cur;
    char pad_5[4];
    int k;
};

extern Manager* g_00420fc8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
static __attribute__((noinline)) bool stub_00420a80(Manager* m, int k) {
    asm("");
    return (bool)1;
}
int fn_00420fc8(Value* args) {
    if (!stub_00420a80(g_00420fc8_0, 1)) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00420fc8_0->heap, 0);
    Record* r = &g_00420fc8_0->recs[g_00420fc8_0->cur];
    int count = fn_00041b4c(args++);
    int* p = (int*)fn_00031c3c(heap_ptr, count * 4, 16, 0);
    if (!p) {
        return 0;
    }
    fn_00bc2f30(p, 0, count * 4);
    r->count = count;
    r->list = p;
    r->a = fn_00041b4c(args);
    g_00420fc8_0->k = 0;
    return 1;
}
}
