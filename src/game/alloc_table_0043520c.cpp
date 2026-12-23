/* Script command: gives the current record one sub-record, all of whose
   entries take the record's id. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char pad_1[8];
    int id;
    char pad_2[68];
};

struct Record {
    int id;
    char pad_3[8];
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

extern Manager* g_0043520c_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0043520c(Value* args) {
    Record* r = &g_0043520c_0->recs[g_0043520c_0->cur];
    r->id = fn_00041b4c(args);
    void* heap_ptr = fn_0037a39c(g_0043520c_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    r->count = 1;
    r->cur = 0;
    r->list = (Sub*)fn_00031c3c(heap_ptr, sizeof(Sub), 16, 0);
    if (!r->list) {
        return 0;
    }
    fn_00bc2f30(r->list, 0, sizeof(Sub));
    for (u16 i = 0; i < r->count; i++) {
        r->list[i].id = r->id;
    }
    return 1;
}
}
