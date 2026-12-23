/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[12];
};

struct Manager {
    char pad_2[1308];
    void* heap;
    char pad_3[12];
    void* ok;
    int count;
    int cur;
    It* recs;
};

extern Manager* g_0044d084_0;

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
int fn_0044d084(Value* args) {
    if (!g_0044d084_0->ok) {
        return 0;
    }
    if (g_0044d084_0->count and g_0044d084_0->recs) {
        return 1;
    }
    g_0044d084_0->count = fn_00041b4c(args);
    g_0044d084_0->cur = 0;
    g_0044d084_0->count = 64;
    void* heap_ptr = fn_0037a39c(g_0044d084_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (g_0044d084_0->count) {
        u32 size = g_0044d084_0->count * sizeof(It);
        g_0044d084_0->recs = (It*)get(heap_ptr, size);
        if (size) {
            if (!g_0044d084_0->recs) {
                return 0;
            }
            fn_00bc2f30(g_0044d084_0->recs, 0, size);
        }
    } else {
        g_0044d084_0->recs = 0;
    }
    return 1;
}
}
