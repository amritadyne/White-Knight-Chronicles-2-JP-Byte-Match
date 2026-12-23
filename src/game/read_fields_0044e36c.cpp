/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C"

    extern "C" void
    fn_0003996c(void*, int, int);
struct It {
    int a, b, c;
};

struct Record {
    int a;
    union {
        int i;
        u8 count;
    };
    union {
        It* list;
        int li;
    };
};

struct Manager {
    void* o;
    u16 k;
    char pad_1[1302];
    void* heap;
    char pad_2[20];
    u32 cur;
    Record* recs;
};

extern Manager* g_0044e36c_0;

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
static __attribute__((noinline)) bool stub_004499c4(Manager* m, u32 id) {
    asm("");
    return (bool)1;
}
int fn_0044e36c(Value* args) {
    if (g_0044e36c_0->cur >= 64) {
        g_0044e36c_0->cur--;
        fn_0003996c(g_0044e36c_0->o, 219, 1);
        return 1;
    }
    int id = fn_00041b4c(args);
    int count = fn_00041b4c(args + 1);
    if (!count) {
        return 1;
    }
    u32 j = id;
    if (!stub_004499c4(g_0044e36c_0, id)) {
        if (g_0044e36c_0->o) {
            g_0044e36c_0->cur--;
            fn_0003996c(g_0044e36c_0->o, 219, 1);
            return 1;
        }
    }
    Record* r = &g_0044e36c_0->recs[g_0044e36c_0->cur];
    r->a = j;
    r->i = 0;
    r->li = 0;
    void* heap_ptr = fn_0037a39c(g_0044e36c_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    r->count = count;
    r->list = (It*)get(heap_ptr, count * 12);
    if (r->list) {
        fn_00bc2f30(r->list, 0, count * 12);
    }
    g_0044e36c_0->k = 0;
    return 1;
}
}
