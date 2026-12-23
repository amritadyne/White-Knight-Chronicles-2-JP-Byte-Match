/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub2 {
    char b[16];
};

struct Sub {
    char pad_1[48];
    Sub2* list;
    u16 count;
    u16 cur;
    char pad_2[24];
};

struct Record {
    char pad_3[12];
    u16 count;
    u16 cur;
    Sub* list;
};

struct Manager {
    char pad_4[4];
    void* heap;
    char pad_5[4];
    int cur;
    Record* recs;
};

extern Manager* g_00434dfc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00434dfc(Value* args) {
    if (!g_00434dfc_0->recs[g_00434dfc_0->cur].list) {
        return 0;
    }
    if (!g_00434dfc_0->recs[g_00434dfc_0->cur].count) {
        return 0;
    }
    Sub* set = &g_00434dfc_0->recs[g_00434dfc_0->cur].list[g_00434dfc_0->recs[g_00434dfc_0->cur].cur];
    set->count = fn_00041b4c(args);
    set->list = 0;
    set->cur = 0;
    void* heap_ptr = fn_0037a39c(g_00434dfc_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (set->count) {
        u32 size = set->count * sizeof(Sub2);
        if (size == 0) {
            set->list = 0;
        } else {
            set->list = (Sub2*)fn_00031c3c(heap_ptr, size, 16, 0);
            if (!set->list) {
                return 0;
            }
            fn_00bc2f30(set->list, 0, size);
        }
    }
    return 1;
}
}
