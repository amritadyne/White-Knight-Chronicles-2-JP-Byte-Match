/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct Sub {
    char pad_1[28];
    u32 count;
    int* list;
    char pad_2[8];
};

struct Record {
    char pad_3[12];
    int ok;
    char pad_4[40];
    Sub* list;
    char pad_5[68];
};

struct Manager {
    int k;
    char pad_6[228];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00479b14_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00479b14(Value* args, int argc) {
    if (!g_00479b14_0->heap) {
        return 0;
    }
    if (!g_00479b14_0->recs) {
        return 0;
    }
    if (!g_00479b14_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00479b14_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (!fn_0037a3c4(g_00479b14_0->heap, 1)) {
        return 0;
    }
    Record* q = &g_00479b14_0->recs[g_00479b14_0->cur - 1];
    if (!q->ok) {
        return 0;
    }
    Sub* r = &q->list[g_00479b14_0->k - 1];
    r->count = argc;
    if (argc) {
        u32 size = argc * 4;
        r->list = (int*)fn_00031c3c(heap_ptr, size, 16, 0);
        if (r->list) {
            fn_00bc2f30(r->list, 0, size);
        }
        u32 m = argc;
        int* p = r->list;
        for (u32 i = 0; i != m; i++) {
            *p = fn_00041b4c(args++);
            p++;
        }
    } else {
        r->list = 0;
    }
    return 1;
}
}
