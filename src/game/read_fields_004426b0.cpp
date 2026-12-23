/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[16];
};

struct Record {
    int a;
    It* list;
    u8 count;
};

struct Manager {
    char pad_2[16];
    void* heap;
    u32 count;
    u32 cur;
    Record* recs;
    char pad_3[24];
    u16 k;
};

extern Manager* g_004426b0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_00441100(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_004426b0(Value* args) {
    Manager* m = g_004426b0_0;
    g_004426b0_0->k = 0;
    if (!stub_00441100(g_004426b0_0)) {
        return 0;
    }
    if (g_004426b0_0->cur >= g_004426b0_0->count) {
        return 0;
    }
    Record* r = &g_004426b0_0->recs[g_004426b0_0->cur];
    r->a = 0;
    r->list = 0;
    r->count = 0;
    r->a = fn_00041b4c(args++);
    r->count = fn_00041b4c(args);
    if (!g_004426b0_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_004426b0_0->heap, 0);
    u32 size = r->count * sizeof(It);
    if (size) {
        It* p = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(p, 0, size);
        r->list = p;
    }
    return 1;
}
}
