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
    char pad_1[4];
    u8 count;
    Sub* list;
};

struct Own {
    char pad_2[8];
    Record* recs;
};

struct Manager {
    char pad_3[4];
    u16 cur;
    u16 k;
    char pad_4[1300];
    void* heap;
    char pad_5[20];
    int own;
    Own* owns;
};

extern Manager* g_0044cf6c_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0044cf6c(Value* args) {
    int count = fn_00041b4c(args);
    Record* r = &g_0044cf6c_0->owns[g_0044cf6c_0->own].recs[g_0044cf6c_0->cur];
    void* heap_ptr = fn_0037a39c(g_0044cf6c_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    r->count = count;
    u32 size = count * sizeof(Sub);
    if (size) {
        r->list = (Sub*)fn_00031c3c(heap_ptr, size, 16, 0);
        if (r->list) {
            fn_00bc2f30(r->list, 0, size);
        }
    } else {
        r->list = 0;
    }
    g_0044cf6c_0->k = 0;
    return 1;
}
}
