/* Script command: makes room for as many records as the first value says and
   clears them. No records leave an empty list. */
#include "wkc2.h"

struct Value {
    int type;
    int value;
};
struct Record {
    u32 words[4];
};
struct Manager {
    int state;
    char pad_4[196];
    void* heap;
    int count;
    u32 f_e0;
    Record* list;
};
extern Manager* g_00478104_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void* heap, int);
void* fn_00031c3c(void* heap, u32 size, int align, int);
void* fn_00bc2f30(void*, int, u32);

int fn_00478204(Value* a) {
    if (g_00478104_0->heap == 0) {
        return 0;
    }
    void* heap = fn_0037a39c(g_00478104_0->heap, 0);
    if (!heap) {
        return 0;
    }
    int n = fn_00041b4c(a);
    g_00478104_0->count = n;
    if (n == 0) {
        g_00478104_0->list = 0;
    } else {
        g_00478104_0->list = (Record*)fn_00031c3c(heap, n * sizeof(Record), 16, 0);
        fn_00bc2f30(g_00478104_0->list, 0, n * sizeof(Record));
    }
    g_00478104_0->state = 0;
    return 1;
}
}
