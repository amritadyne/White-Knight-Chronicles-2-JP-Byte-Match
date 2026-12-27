/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char b[4];
};

struct Record {
    char pad_1[8];
    u8 count;
    char pad_2[3];
    Sub* list;
    char pad_3[4];
};

struct Manager {
    int state;
    char pad_4[20];
    void* heap;
    int f1c;
    int cur;
    Record* recs;
};

extern Manager* g_00490628_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00490628(Value* args) {
    if (!g_00490628_0->recs) {
        return 0;
    }
    if (!g_00490628_0->f1c) {
        return 0;
    }
    if (!g_00490628_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00490628_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    Record* r = &g_00490628_0->recs[g_00490628_0->cur - 1];
    if (count) {
        r->count = count;
        r->list = (Sub*)fn_00031c3c(heap_ptr, count * sizeof(Sub), 16, 0);
        fn_00bc2f30(r->list, 0, count * sizeof(Sub));
    } else {
        r->list = 0;
        r->count = 0;
    }
    g_00490628_0->state = 0;
    return 1;
}
}
