/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It148 {
    char pad_1[148];
};

struct Record {
    char pad_2[28];
    u16 count;
    char pad_3[2];
    It148* list;
};

struct Manager {
    int k;
    char pad_4[4];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004b2218_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}
static inline void* get(void* heap_ptr, u32 size) {
    if (size == 0) {
        return 0;
    }
    return fn_00031c3c(heap_ptr, size, 16, 0);
}

extern "C" {
int fn_004b2218(Value* args) {
    if (g_004b2218_0->recs && g_004b2218_0->count && g_004b2218_0->heap) {
        void* heap_ptr = fn_0037a39c(g_004b2218_0->heap, 0);
        if (heap_ptr) {
            Record* r = &g_004b2218_0->recs[g_004b2218_0->cur];
            int count = fn_00041b4c(args);
            if (count) {
                r->count = count;
                u32 size = count * 148;
                r->list = (It148*)get(heap_ptr, size);
                if (r->list) {
                    fn_00bc2f30(r->list, 0, size);
                }
                g_004b2218_0->k = 0;
                return 1;
            }
        }
    }
    return 0;
}
}
