/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct Record {
    u16 id;
    char pad_1[38];
};

struct Manager {
    char pad_2[112];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00478bb4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00478bb4(Value* args) {
    g_00478bb4_0->count = 0;
    g_00478bb4_0->cur = 0;
    g_00478bb4_0->recs = 0;
    if (!g_00478bb4_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00478bb4_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    if (count) {
        g_00478bb4_0->count = count;
        g_00478bb4_0->cur = 0;
        u32 size = count * sizeof(Record);
        g_00478bb4_0->recs = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_00478bb4_0->recs, 0, size);
        Record* r = g_00478bb4_0->recs;
        for (u32 i = 0; i < g_00478bb4_0->count; i++) {
            r->id = -1;
            r++;
        }
    }
    return 1;
}
}
