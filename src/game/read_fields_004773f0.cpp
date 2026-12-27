/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" union Any {
    int i;
    char c[4];
};

struct S8 {
    char pad_1[8];
};

struct It {
    int a, b, c;
    S8* list;
};

struct Record {
    int a;
    int count;
    It* list;
};

struct Manager {
    char pad_2[252];
    void* ok;
    char pad_3[12];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004773f0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004773f0(Value* args) {
    if (g_004773f0_0->recs) {
        if (g_004773f0_0->ok) {
            void* heap_ptr = fn_0037a39c(g_004773f0_0->heap, 0);
            if (heap_ptr) {
                Record* r = &g_004773f0_0->recs[g_004773f0_0->cur - 1];
                It* p = &r->list[r->count];
                p->a = fn_00041b4c(&args[0]);
                p->b = fn_00041b4c(&args[2]);
                int count = fn_00041b4c(&args[3]);
                p->c = 0;
                u32 size = count * 8;
                if (count) {
                    p->list = (S8*)fn_00031c3c(heap_ptr, size, 16, 0);
                    fn_00bc2f30(p->list, 0, size);
                } else {
                    p->list = 0;
                }
                r->count++;
                return 1;
            }
        }
    }
    return 0;
}
}
