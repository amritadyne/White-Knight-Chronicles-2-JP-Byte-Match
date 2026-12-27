/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    u32 u;
    float f;
    char* size;
};

struct It {
    char pad_1[20];
};

struct Record {
    char* a;
    int b, c, d;
    It* list;
};

struct Manager {
    char pad_2[232];
    void* h2;
    char pad_3[48];
    void* heap;
    u32 count;
    u32 cur;
    Record* recs;
};

extern Manager* g_00479824_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00479824(Value* args) {
    if (g_00479824_0->cur < g_00479824_0->count) {
        if (g_00479824_0->heap) {
            if (g_00479824_0->recs) {
                void* heap_ptr = fn_0037a39c(g_00479824_0->heap, 0);
                if (heap_ptr) {
                    if (fn_0037a3c4(g_00479824_0->h2, 1)) {
                        Record* r = &g_00479824_0->recs[g_00479824_0->cur];
                        r->a = fn_00041bd0(args++);
                        r->b = fn_00041b4c(args);
                        r->c = fn_00041b4c(&args[2]);
                        r->d = 0;
                        int z = fn_00041b4c(&args[3]);
                        if (z) {
                            u32 size = z * sizeof(It);
                            r->list = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
                            if (r->list) {
                                fn_00bc2f30(r->list, 0, size);
                            }
                        } else {
                            r->list = 0;
                        }
                        g_00479824_0->cur++;
                        return 1;
                    }
                }
            }
        }
    }
    return 0;
}
}
