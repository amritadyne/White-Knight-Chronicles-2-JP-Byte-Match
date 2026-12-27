/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[16];
};

struct Record {
    int a, b;
    It* list;
};

struct Manager {
    char pad_2[252];
    void* ok;
    char pad_3[12];
    void* heap;
    u32 count;
    u32 cur;
    Record* recs;
};

extern Manager* g_00477568_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00477568(Value* args) {
    if (!g_00477568_0->recs) {
        return 0;
    }
    if (!g_00477568_0->ok) {
        return 0;
    }
    if (g_00477568_0->cur > g_00477568_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00477568_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    Record* r = &g_00477568_0->recs[g_00477568_0->cur];
    args++;
    r->a = fn_00041b4c(args++);
    int count = fn_00041b4c(args);
    r->b = 0;
    u32 size = count * sizeof(It);
    r->list = count ? (It*)fn_00031c3c(heap_ptr, size, 16, 0) : 0;
    if (count) {
        fn_00bc2f30(r->list, 0, size);
    }
    g_00477568_0->cur++;
    return 1;
}
}
