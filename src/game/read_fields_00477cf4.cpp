/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" union Any {
    int i;
    char c[4];
};

struct Record {
    char pad_1[20];
    u32 count;
    int* list;
    char pad_2[100];
};

struct Manager {
    char pad_3[232];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00477cf4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00477cf4(Value* args, int argc) {
    if (!g_00477cf4_0->heap) {
        return 0;
    }
    if (!g_00477cf4_0->recs) {
        return 0;
    }
    if (!g_00477cf4_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00477cf4_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    Record* r = &g_00477cf4_0->recs[g_00477cf4_0->cur - 1];
    r->count = argc;
    if (argc) {
        r->list = (int*)fn_00031c3c(heap_ptr, argc * 4, 16, 0);
        if (r->list) {
            fn_00bc2f30(r->list, 0, argc * 4);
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
