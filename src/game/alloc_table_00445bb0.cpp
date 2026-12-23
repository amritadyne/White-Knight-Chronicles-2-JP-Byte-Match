/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char b[8];
};

struct Record {
    int id;
    Sub* list;
    u16 count;
};

struct Manager {
    char pad_1[4];
    void* heap;
    char pad_2[24];
    u16 cur;
    char pad_3[6];
    Record* recs;
    Sub* sub;
};

extern Manager* g_00445bb0_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00445bb0(Value* args) {
    Record* r = &g_00445bb0_0->recs[g_00445bb0_0->cur];
    r->id = fn_00041b4c(args);
    u16 count = fn_00041b4c(args + 1);
    r->count = count;
    void* heap_ptr = fn_0037a39c(g_00445bb0_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    u32 size = count * sizeof(Sub);
    if (size == 0) {
        return 0;
    }
    r->list = (Sub*)fn_00031c3c(heap_ptr, size, 16, 0);
    fn_00bc2f30(r->list, 0, size);
    g_00445bb0_0->sub = r->list;
    return 1;
}
}
