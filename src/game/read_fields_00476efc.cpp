/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    int id;
    char pad_1[36];
};

struct Record {
    char pad_2[10];
    u16 count;
    char pad_3[4];
    It* list;
    char pad_4[8];
};

struct Manager {
    char pad_5[320];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00476efc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00476efc(Value* args, int argc) {
    if (!g_00476efc_0->heap) {
        return 0;
    }
    if (!g_00476efc_0->recs) {
        return 0;
    }
    if (!g_00476efc_0->count) {
        return 0;
    }
    Record* r = &g_00476efc_0->recs[g_00476efc_0->cur];
    void* heap_ptr = fn_0037a39c(g_00476efc_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    r->count = 0;
    r->list = 0;
    u32 size = argc * sizeof(It);
    if (size) {
        r->list = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
        if (r->list) {
            fn_00bc2f30(r->list, 0, size);
            r->count = argc;
            u32 m = argc;
            It* p = r->list;
            for (u32 i = 0; i != m; i++) {
                p->id = fn_00041b4c(args++);
                p++;
            }
        }
    }
    return 1;
}
}
