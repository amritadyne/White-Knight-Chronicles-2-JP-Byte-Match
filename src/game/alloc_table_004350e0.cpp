/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char b[28];
};

struct Record {
    char pad_1[4];
    u16 count;
    u16 cur;
    Sub* list;
    char pad_2[8];
};

struct Manager {
    char pad_3[4];
    void* heap;
    char pad_4[4];
    int cur;
    Record* recs;
};

extern Manager* g_004350e0_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004350e0(Value* args) {
    Record* r = &g_004350e0_0->recs[g_004350e0_0->cur];
    r->count = fn_00041b4c(args);
    r->cur = 0;
    void* heap_ptr = fn_0037a39c(g_004350e0_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int ret = 1;
    if (r->count) {
        u32 size = r->count * sizeof(Sub);
        if (size == 0) {
            r->list = 0;
        } else {
            r->list = (Sub*)fn_00031c3c(heap_ptr, size, 16, 0);
            if (r->list) {
                fn_00bc2f30(r->list, 0, size);
            } else {
                ret = 0;
            }
        }
    }
    return ret;
}
}
