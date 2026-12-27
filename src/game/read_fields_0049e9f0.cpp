/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct Record {
    int a;
    int* list;
    u16 count;
};

struct Manager {
    char pad_1[96];
    void* heap;
    u32 count;
    u32 cur;
    Record* recs;
    char pad_2[4046];
    u16 k;
    bool ok;
};

static inline Record* at(Record* l, u32 i) {
    return &l[i];
}
static inline Record* at2(u32 i, Record* l) {
    return &l[i];
}
extern Manager* g_0049e9f0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0049e9f0(Value* args) {
    int ret = 0;
    if (g_0049e9f0_0->ok) {
        void* hp = g_0049e9f0_0->heap;
        Record* l = g_0049e9f0_0->recs;
        u32* c = &g_0049e9f0_0->cur;
        if (hp) {
            if (g_0049e9f0_0->count) {
                if (*c < g_0049e9f0_0->count) {
                    void* heap_ptr = fn_0037a39c(hp, 0);
                    Record* r = (Record*)(*c * 12 + (u32)l);
                    r->a = 0;
                    r->list = 0;
                    r->count = 0;
                    u32 count = fn_00041b4c(args++);
                    r->a = fn_00041b4c(args);
                    r->count = count;
                    u32 size = count * 4;
                    r->list = (int*)fn_00031c3c(heap_ptr, size, 16, 0);
                    fn_00bc2f30(r->list, 0, size);
                    g_0049e9f0_0->k = 0;
                    ret = 1;
                }
            }
        }
    }
    return ret;
}
}
